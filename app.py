
import streamlit as st
import os
import hashlib

from dotenv import load_dotenv
from pypdf import PdfReader

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Intelligent Document Assistant",
    page_icon="📚"
)

# Application title
st.title("📚 Intelligent Document Assistant")

st.write("Upload a PDF and have a conversation with your document.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Initialize document storage
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "document_id" not in st.session_state:
    st.session_state.document_id = None

# PDF upload
uploaded_file = st.file_uploader(
    "Choose a PDF document",
    type=["pdf"]
)

if uploaded_file is not None:

    # Read uploaded PDF
    pdf_bytes = uploaded_file.getvalue()

    # Identify the uploaded document
    document_id = hashlib.md5(pdf_bytes).hexdigest()

    # Process only when a new PDF is uploaded
    if document_id != st.session_state.document_id:

        with st.spinner("Processing your PDF..."):

            # Save PDF
            os.makedirs("data", exist_ok=True)

            file_path = os.path.join("data", uploaded_file.name)

            with open(file_path, "wb") as file:
                file.write(pdf_bytes)

            # Extract PDF text
            reader = PdfReader(file_path)

            document_text = ""

            for page in reader.pages:
                document_text += page.extract_text() or ""

            # Split document into chunks
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200
            )

            chunks = text_splitter.split_text(document_text)

            if chunks:

                # Create embeddings
                embeddings = HuggingFaceEmbeddings(
                    model_name="sentence-transformers/all-MiniLM-L6-v2"
                )

                # Create FAISS database
                vector_store = FAISS.from_texts(
                    chunks,
                    embedding=embeddings
                )

                st.session_state.vector_store = vector_store
                st.session_state.document_id = document_id

                # Clear previous chat for a new document
                st.session_state.messages = []

                st.success("PDF processed successfully!")

            else:
                st.session_state.vector_store = None
                st.warning("No readable text found in this PDF.")

    # Show document information
    if st.session_state.vector_store is not None:

        st.success(f"Document ready: {uploaded_file.name}")

        st.write("### 💬 Chat with Your Document")

        # Display previous conversations
        for message in st.session_state.messages:

            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        # Chat input
        question = st.chat_input(
            "Ask a question about your PDF..."
        )

        if question:

            # Display user question
            st.session_state.messages.append(
                {"role": "user", "content": question}
            )

            with st.chat_message("user"):
                st.markdown(question)

            # Generate AI answer
            with st.chat_message("assistant"):

                with st.spinner("Finding your answer..."):

                    try:

                        # Retrieve relevant chunks
                        relevant_chunks = (
                            st.session_state.vector_store.similarity_search(
                                question,
                                k=3
                            )
                        )

                        context = "\n\n".join(
                            chunk.page_content
                            for chunk in relevant_chunks
                        )

                        # Connect to Groq
                        llm = ChatGroq(
                            model="openai/gpt-oss-120b",
                            temperature=0
                        )

                        # Prepare prompt
                        prompt = f"""
                        You are an intelligent document assistant.

                        Answer the question using only the
                        information in the document context.

                        If the answer is not available in the
                        context, clearly say that the document
                        does not contain enough information.

                        Document Context:
                        {context}

                        User Question:
                        {question}

                        Answer:
                        """

                        response = llm.invoke(prompt)

                        answer = response.content

                        st.markdown(answer)

                        # Save answer in chat history
                        st.session_state.messages.append(
                            {"role": "assistant", "content": answer}
                        )

                    except Exception as e:
                        st.error(f"Something went wrong: {e}")

else:
    st.info("Please upload a PDF document to start chatting.")
