# HR Policy AI Assistant

An intelligent AI-powered HR Policy Assistant built using **Retrieval-Augmented Generation (RAG)**, **Google Gemini**, **LangChain**, **Hugging Face**, and **Qdrant**.

This application enables users to interact with HR policy documents through natural language questions and receive relevant, context-based answers using semantic search and generative AI.

---

## Project Overview

HR policies often contain important information about employee benefits, leave policies, attendance, working hours, and other organizational rules. Finding specific information in lengthy documents can be time-consuming.

The **HR Policy AI Assistant** simplifies this process by combining semantic search with a Large Language Model (LLM).

Users can ask questions in natural language. The application retrieves relevant information from HR policy documents using vector similarity search and uses Google Gemini to generate clear and meaningful answers.

## Key Features

- **AI-Powered Question Answering:** Ask HR-related questions in natural language.
- **Retrieval-Augmented Generation (RAG):** Generates answers using retrieved HR policy context.
- **Semantic Search:** Finds relevant information based on the meaning of a question.
- **Google Gemini Integration:** Uses Gemini for AI-powered response generation.
- **Qdrant Vector Database:** Stores and retrieves document embeddings.
- **Hugging Face Embeddings:** Converts text into vector representations.
- **Interactive Streamlit Interface:** Provides a user-friendly chat experience.
- **Chat Sessions:** Supports multiple conversations and chat history during an application session.
- **PDF Source References:** Displays relevant source page numbers with answers.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive user interface |
| LangChain | RAG and LLM integration |
| Google Gemini | AI response generation |
| Hugging Face | Embedding integration |
| Sentence Transformers | Text embedding generation |
| Qdrant | Vector database |
| PyPDF | PDF document loading |

### Embedding Model

`sentence-transformers/all-MiniLM-L6-v2`

### Language Model

`gemini-3.5-flash-lite`

---

## Project Structure

```text
HR_POLICY/
│
├── Rag/
│   ├── app.py
│   ├── rag_chat.py
│   ├── llm.py
│   ├── simility_search_engine.py
│   ├── vectorstore.py
│   ├── stored_vector_db.py
│   ├── Data_loader.py
│   ├── chunking.py
│   ├── embedding.py
│   ├── store_vectors.py
│   └── check_db.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## System Architecture

The application follows a Retrieval-Augmented Generation (RAG) workflow.

```text
       User HR Policy Documents
                  |
                  v
          PDF Document Loading
                  |
                  v
             Text Chunking
                  |
                  v
          Embedding Generation
                  |
                  v
          Qdrant Vector Storage
                  |
                  v
            User Question
                  |
                  v
             Semantic Search
                  |
                  v
         Relevant Policy Context
                  |
                  v
            Google Gemini
                  |
                  v
          AI-Generated Answer
                  |
                  v
          Streamlit Chat Interface
```

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/lavanya622/HR-Policy-AI-Assistant.git
```

### 2. Navigate to the Project

```bash
cd HR-Policy-AI-Assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Google Gemini API Key

The application requires a Google Gemini API key for AI-powered answer generation.

1. Visit [Google AI Studio](https://aistudio.google.com/).
2. Generate your own API key.
3. Create a `.env` file in the project root directory.
4. Add your API key:

```env
GOOGLE_API_KEY=your_google_api_key_here
```

**Security Note:** Never upload your actual `.env` file or API key to GitHub. Each user must configure their own API key.

---

## Prepare Your Own HR Policy Documents

This repository contains the application source code. HR policy PDFs and generated vector database files are not included.

Users must provide their own HR policy documents.

Create the following folder structure in the project root:

```text
HR_POLICY/
│
└── Data/
    ├── raw_data/
    ├── processed/
    ├── chunk_data/
    └── embedded_data/
```

Place your HR policy PDF files inside:

```text
Data/raw_data/
```

The application processing scripts will generate the required processed documents, text chunks, and embeddings.

---

## Run the Application

Run the following commands from the project root directory.

### Step 1: Load PDF Documents

```bash
python Rag/Data_loader.py
```

Extracts text and metadata from PDF documents and saves the processed content.

### Step 2: Split Documents into Chunks

```bash
python Rag/chunking.py
```

Splits extracted document content into smaller text chunks.

### Step 3: Generate Embeddings

```bash
python Rag/embedding.py
```

Uses the Hugging Face Sentence Transformer model to generate vector embeddings.

### Step 4: Store Vectors in Qdrant

```bash
python Rag/store_vectors.py
```

Stores the generated embeddings and associated document content in the local Qdrant vector database.

### Step 5: Launch the Streamlit Application

```bash
streamlit run Rag/app.py
```

Open the local URL displayed in the terminal to access the HR Policy AI Assistant.

---

## How the Application Works

1. **Document Loading:** Reads HR policy PDF documents and extracts their content.
2. **Text Chunking:** Splits the extracted content into manageable text segments.
3. **Embedding Generation:** Converts text chunks into numerical vector representations.
4. **Vector Storage:** Stores embeddings and document information in Qdrant.
5. **Semantic Retrieval:** Converts the user's question into an embedding and retrieves the most relevant document chunks.
6. **Context Preparation:** Combines retrieved information into context for the language model.
7. **AI Response Generation:** Google Gemini generates an answer using the retrieved HR policy context.
8. **Answer Presentation:** Streamlit displays the response and available PDF source page references.

---

## Example Questions

Users can ask questions such as:

- How many annual leaves can an employee take?
- What is the maximum accumulation limit for Earned Leave?
- What are the maternity leave rules?
- What are the employee retirement rules?
- What is the employee attendance policy?

Answers depend on the HR policy documents provided by the user.

---

## Important Notes

- This repository does not include HR policy documents or pre-generated embeddings.
- Users must provide their own HR policy PDF files.
- Users must generate their own Google Gemini API key.
- The document processing and vector storage steps must be completed before using the application.
- The generated answers depend on the content and quality of the uploaded HR policy documents.
- Do not upload confidential employee information or private organizational documents to a public repository.

---

## Future Enhancements

- Support for additional document formats.
- Improved semantic retrieval and ranking.
- More detailed source citations.
- Persistent conversation history.
- User authentication and access control.
- Cloud deployment support.

---



**Project Repository:** [HR Policy AI Assistant](https://github.com/lavanya622/HR-Policy-AI-Assistant)

---

*Developed using Python, Retrieval-Augmented Generation, Google Gemini, LangChain, Hugging Face, Qdrant, and Streamlit.*
