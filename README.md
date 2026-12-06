# Intelligent PDF Chat Assistant

An AI-powered document assistant that allows users to upload PDF documents and ask multiple questions about their content. Built using Retrieval-Augmented Generation (RAG).

## 🚀 Live Demo

**Try the application here:**

[Open Intelligent PDF Chat Assistant](https://intelligent-pdf-chat-assistant.streamlit.app/)

## Features

- Upload PDF documents.
- Extract text from PDF files.
- Split documents into smaller text chunks.
- Generate text embeddings using Hugging Face.
- Store and search document embeddings using FAISS.
- Ask multiple questions about uploaded documents.
- Maintain chat history during the current session.
- Generate context-based answers using Groq AI.

## Technologies Used

- Python
- Streamlit
- LangChain
- Hugging Face
- FAISS
- Groq API
- PyPDF

## Project Structure

```text
intelligent-document-assistant/
├── app.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
└── data/
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/srithanmai/intelligent-document-assistant.git
```

### 2. Open the project folder

```bash
cd intelligent-document-assistant
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

For macOS/Linux:

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Groq API key

Create a `.env` file in the project folder and add:

```text
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own Groq API key. Never upload your `.env` file to GitHub.

### 7. Run the application

```bash
streamlit run app.py
```

## How It Works

1. The user uploads a PDF document.
2. The application extracts text from the PDF.
3. The extracted text is divided into smaller chunks.
4. Hugging Face generates embeddings for the text chunks.
5. FAISS retrieves relevant information based on the user's question.
6. Groq AI generates answers using the retrieved document content.
7. Streamlit displays answers in an interactive chat interface.

## Future Improvements

- Display source page references.
- Support multiple PDF documents.
- Add persistent chat history.
- Improve document retrieval and answer accuracy.

## Author

Developed as an AI and Data Science portfolio project.

## Links

- **Live Application:** https://intelligent-pdf-chat-assistant.streamlit.app/
- **GitHub Repository:** https://github.com/srithanmai/intelligent-document-assistant