# Importing required Libraries
import os
from dotenv import load_dotenv

from langchain_community.document_loaders import YoutubeLoader
from langchain_mistralai import ChatMistralAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.runnables import chain, RunnableBranch, RunnablePassthrough, RunnableLambda

from langchain.agents import create_agent
from langchain.agents.middleware import SummarizationMiddleware
from langchain_text_splitters import RecursiveCharacterTextSplitter


# Load API Key
load_dotenv()
os.environ['MISTRAL_API_KEY'] = os.getenv('mistral_key')



# LLM
llm = ChatMistralAI(
    model_name='mistral-small-2603',
    temperature = 0.3,
    timeout = 120,
    max_retries = 3
)
print(llm)


# Extract Transcript
def extract_transcript(link: str) -> str:
    if not link or link.strip() == "":
        raise ValueError("YouTube URL is empty")

    try:
        loader = YoutubeLoader.from_youtube_url(link)
        docs = loader.load()

        if not docs:
            raise ValueError("Transcript not available for this video")

        return docs[0].page_content

    except Exception as e:
        raise ValueError(f"Failed to fetch transcript: {str(e)}")

# Text chunking
def get_text_chunks(text, chunk_size = 2000, chunk_overlap=100):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    ) 

    return splitter.split_text(text)

# Agent
agent = create_agent(
    model=llm,
    tools=[],
    system_prompt='''
You are a recursive summarization engine.

Your job:
- Continuously summarize incoming content
- Maintain a concise but complete running summary
- When content grows large, compress older information
- Preserve key technical details, concepts, and relationships
- Output ONLY the updated summary

Think of this as:
A rolling summary that improves as more text arrives and prepares a production ready article.
''',
    middleware=[
        SummarizationMiddleware(
            model=llm,
            trigger=("tokens", 1000),
            keep=("tokens", 200)
        )
    ]
)

# Recursive Summarizer - For Long Videos
def recursive_summarizer(text: str) -> str:
    chunks = get_text_chunks(text)
    running_summary = ""

    for chunk in chunks:
        response = agent.invoke(
            {
                "messages":[
                    {
                        "role": "user",
                        "content": f"""
You are summarizing technical content.

Current summary:
{running_summary}

New content:
{chunk}

While summarizing teh text in the form of article strictly follow
**CRITICAL INSTRUCTIONS**:
- **IGNORE** Introductionary notes like welcome, In this video
- **IGNORE** all channel names, "subscribe", "like", "comment", "follow", "check description"
- **IGNORE** marketing phrases: "my course", "my discord", "affiliate links", "sponsors"
- **FOCUS ONLY** on technical content, code, tutorials, actionable insights

**MANDATORY ARTICLE STRUCTURE** (exact Medium/LinkedIn format):
- Write in **first-person professional tone**
- Use **bold subheadings**, **numbered lists**.
- Include **code snippets** for technical videos
- Make **Actionable Steps** copy-paste ready
- End with **short summary of the article**
"""
                    }
                ]
            }
        )

        running_summary = response["messages"][-1].content

    return running_summary


# Short Summarizer
def short_summarizer(text: str) -> str:
    response = llm.invoke(f"""
Convert this into a structured professional article:

{text}
""")
    
    return response.content


# Router Condition
def is_long_transcript(url: str) -> bool:
    text = extract_transcript(url)
    return len(text) > 1000


# Long Videos Handler
def long_pipeline(url: str) -> str:
    text = extract_transcript(url)
    return recursive_summarizer(text)


# Short videos handler
def short_pipeline(url: str) -> str:
    text = extract_transcript(url)
    return short_summarizer(text)

# Smart Summarizer
smart_summarizer = RunnableBranch(
    (RunnableLambda(is_long_transcript), RunnableLambda(long_pipeline)),
    RunnableLambda(short_pipeline)
)

# Main Function used in app.py
def generate_article(url: str) -> str:
    if not url or url.strip() == "":
        raise ValueError("Empty URL")

    text = extract_transcript(url)

    if len(text) > 1000:
        return recursive_summarizer(text)
    else:
        return short_summarizer(text)

