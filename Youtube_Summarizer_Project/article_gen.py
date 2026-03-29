# Importing required Libraries
import os
from dotenv import load_dotenv

from langchain_mistralai import ChatMistralAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# load api key
load_dotenv()
os.environ['MISTRAL_API_KEY'] = os.getenv('mistral_key')


# LLM
llm = ChatMistralAI(
    model_name='mistral-small-2603',
    temperature = 0.3,
    timeout = 120,
    max_retries = 3
)


# prompt template
web_template = ChatPromptTemplate.from_template("""
You are a Senior Frontend Developer.

Convert the given article into a **production-ready modern webpage**.

STRICT OUTPUT FORMAT:

--html--
[HTML CODE]
--html--

--css--
[CSS CODE]
--css--

--js--
[JS CODE]
--js--

REQUIREMENTS:
- Mobile-first responsive design
- Clean typography (like Medium/Dev.to)
- Dark/light theme toggle
- Smooth UI interactions
- SEO meta tags
- Accessibility support

ARTICLE:
{article}
                                                """)

# creating a webpage chain
web_chain = web_template | llm | StrOutputParser()

# main function
def generate_website(article: str):
    """Converts article -> HTML, CSS, JS format"""

    res = web_chain.invoke(
        {"article": article}
    )

    try:
        html = res.split('--html--')[1].strip()
        css = res.split('--css--')[1].strip()
        js = res.split('--js--')[1].strip()
    except Exception:
        raise ValueError("Model output format incorrect. Try again!")
    
    return html, css, js
