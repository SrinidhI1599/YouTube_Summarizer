# 🎥 YouTube Content Summarizer → Article + Website Generator

## 🚀 Overview

This project converts YouTube videos into:

* 📄 Structured Articles
* 🌐 Simple Web Pages

It extracts transcripts, summarizes them using LLMs, and generates readable content automatically.

---

## 🧠 Features

* 🔗 Input YouTube URL
* 🌍 Supports English content videos (outputs in English)
* ✂️ Chunk-based summarization (handles long transcripts)
* ⚡ Retry with exponential backoff (handles API rate limits)
* 📰 Article generation
* 🌐 Basic website generation
* 🎨 Streamlit UI

---

## 🏗️ Project Structure

```
.
├── app.py               # Streamlit UI
├── summarizer.py        # Core logic (transcript + LLM calls)
├── article_gen.py       # Article & website generation
├── .env                 # API keys (not committed)
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

```bash
git clone <your-repo-url>
cd Youtube_Summarizer_Project
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Setup Environment Variables

Create a `.env` file:

```
MISTRAL_API_KEY=your_api_key_here
```

---

## ▶️ Run Application

```bash
streamlit run app.py
```

---

## 🧩 How It Works

1. Extract transcript from YouTube
2. Split transcript into chunks
3. Summarize each chunk using LLM
4. Combine summaries
5. Generate final article
6. Convert to webpage

---

## 🔁 Handling API Errors

### 401 Unauthorized

* Check API key
* Ensure `.env` is loaded

### 429 Rate Limit

Handled using:

* Exponential backoff
* Chunking
* Reduced request frequency

---

## 🧪 Example Usage

1. Paste YouTube URL
2. Click "Generate"
3. View article + website output

---

## 🛠️ Tech Stack

* Python
* Streamlit
* LLM API (Mistral / alternatives)
* YouTube Transcript API

---

## 📌 Future Improvements

* Add RAG (Retrieval-Augmented Generation)
* Support multiple LLM providers
* Add caching layer
* Deploy on cloud (AWS / Docker)

---

## 🤝 Contributing

Feel free to fork and improve this project.

---

## 📄 License

This project is open-source and available under the MIT License.

---

## 💡 Author

Developed as part of a Generative AI learning project.
