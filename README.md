# HR Policy AI Assistant

An AI-powered HR Policy Assistant that helps users understand and retrieve information from HR policy documents using **Retrieval-Augmented Generation (RAG)**, **Google Gemini**, and **Semantic Search**.

The application allows users to ask questions in natural language and receive context-based answers from the available HR policy documents.

---

## Project Overview

Understanding HR policies can be time-consuming, especially when information is spread across multiple documents.

The **HR Policy AI Assistant** simplifies this process by combining document processing, vector-based semantic search, and a Large Language Model (LLM).

Users can ask HR-related questions, and the system retrieves relevant information from the indexed policy documents before generating an answer using Google Gemini.

### Key Highlights

- AI-powered HR policy question answering.
- Retrieval-Augmented Generation (RAG) architecture.
- Semantic search for retrieving relevant policy information.
- Google Gemini integration for answer generation.
- Vector database integration using Qdrant.
- Natural language interaction through a Streamlit interface.
- Context-based responses to reduce unsupported answers.

---

## Architecture

The project follows a Retrieval-Augmented Generation (RAG) workflow.

```text
        HR Policy Documents
                 |
                 v
          Document Loading
                 |
                 v
          Text Chunking
                 |
                 v
          Text Embeddings
                 |
                 v
         Qdrant Vector Store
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
         Generated Answer
                 |
                 v
         Streamlit Interface
```

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| LangChain | LLM and RAG integration |
| Google Gemini | AI-powered answer generation |
| Hugging Face | Text embedding models |
| Sentence Transformers | Semantic text embeddings |
| Qdrant | Vector database |
| Python-dotenv | Environment variable management |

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

├── .gitignore
├── requirements.txt
└── README.md
```

*Note: Data directories may need to be created locally. Generated databases and private HR documents are not included in the public repository.*

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/lavanya622/HR-Policy-AI-Assistant.git
```

### 2. Navigate to the Project Directory

```bash
cd HR-Policy-AI-Assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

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

The project uses Google Gemini for AI-powered response generation.

1. Visit [Google AI Studio](https://aistudio.google.com/).
2. Generate your own Google Gemini API key.
3. Create a `.env` file in the project root directory.
4. Add the following configuration:

```env
GOOGLE_API_KEY=your_google_api_key_here
```

**Important:** Never upload your actual `.env` file or API key to GitHub. The `.env.example` file is provided as a configuration template.

---

## Running the Application

### Step 1: Prepare the HR Policy Documents

Place your permitted HR policy documents in the appropriate raw-data directory.

### Step 2: Process the Documents

Run the document-processing scripts from the project root in the appropriate order:

```bash
python Rag/Data_loader.py
python Rag/chunking.py
python Rag/embedding.py
python Rag/store_vectors.py
```

These scripts support the document preparation and vector storage workflow. Ensure that the required input documents and database configuration are available.

### Step 3: Launch the Application

```bash
streamlit run Rag/app.py
```

The Streamlit application will open in your browser.

---

## How It Works

1. **Document Loading:** HR policy documents are loaded for processing.
2. **Text Chunking:** Document content is divided into smaller text segments.
3. **Embedding Generation:** Text segments are converted into numerical vector representations.
4. **Vector Storage:** Embeddings are stored in the Qdrant vector database.
5. **Semantic Search:** When a user asks a question, relevant policy information is retrieved.
6. **Answer Generation:** Retrieved context is passed to Google Gemini.
7. **Response Display:** The generated answer is presented through the Streamlit application.

---

## Example Questions

Users can ask questions such as:

- What is the leave policy?
- What is the employee attendance policy?
- What are the company working hours?
- What is the maternity leave policy?
- What is the employee resignation procedure?

*The answers depend on the information available in the loaded HR policy documents.*

---

## Security and Privacy

- Keep API keys in environment variables.
- Never commit `.env` files to GitHub.
- Use your own Google Gemini API key.
- Do not upload confidential employee information or private HR documents to a public repository.
- Follow your organization's data privacy and security policies when processing HR documents.

---

## Future Enhancements

- Support for additional document formats.
- Improved document retrieval and ranking.
- Source references for generated answers.
- Conversation history and chat memory.
- User authentication and role-based access.
- Enhanced user interface and deployment options.

---


## License

This project is intended for educational and demonstration purposes. Add an appropriate open-source license before permitting reuse or redistribution.

---

**Built with Python, LangChain, Google Gemini, Hugging Face, Qdrant, and Streamlit.**
