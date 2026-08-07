# 🤖 Agentic RAG Document Search

![Python](https://img.shields.io/badge/Python-3.12-blue)
![LangChain](https://img.shields.io/badge/LangChain-1.x-green)
![LangGraph](https://img.shields.io/badge/LangGraph-Agent-orange)
![FAISS](https://img.shields.io/badge/VectorDB-FAISS-red)
![HuggingFace](https://img.shields.io/badge/LLM-HuggingFace-yellow)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B)
![License](https://img.shields.io/badge/License-MIT-purple)

An **Agentic Retrieval-Augmented Generation (RAG)** system built using **LangGraph**, **LangChain**, **FAISS**, and **Hugging Face Llama models**. The application intelligently retrieves relevant information from user-provided documents and external knowledge sources using a **ReAct Agent** capable of tool calling.

The system supports multiple document sources, performs semantic search using vector embeddings, and generates grounded responses through an interactive Streamlit interface.

---

# 🚀 Features

- 🤖 Agentic RAG powered by **LangGraph**
- 🧠 ReAct Agent for intelligent reasoning and tool selection
- 🔍 Semantic search using **FAISS Vector Database**
- 🦙 Hugging Face Llama-based Large Language Model
- 📚 Wikipedia integration for external knowledge retrieval
- 📄 Supports multiple document sources:
  - URLs
  - PDF files
  - Folder containing PDFs
  - TXT files
- ⚡ Fast vector retrieval using Sentence Transformers
- 💻 Interactive Streamlit Web UI
- 🧩 Modular and extensible architecture
- 🔄 Easily replaceable LLMs, embedding models, retrievers, and vector stores

---

# 🏗️ System Architecture

```text
                          User Question
                                │
                                ▼
                    ┌──────────────────────┐
                    │     LangGraph Flow   │
                    └──────────┬───────────┘
                               │
                ┌──────────────┴──────────────┐
                │                             │
                ▼                             ▼
      Document Retriever             Wikipedia Search
                │                             │
                └──────────────┬──────────────┘
                               ▼
                     ReAct Agent (LLM)
                               │
                               ▼
                   Grounded Final Response
```

---

# ⚙️ Tech Stack

| Category | Technology |
|----------|------------|
| Language | Python |
| Framework | LangChain |
| Agent Framework | LangGraph |
| LLM | Hugging Face Llama-based Model |
| Embeddings | Sentence Transformers |
| Vector Database | FAISS |
| UI | Streamlit |
| Tool | Wikipedia API |
| Document Processing | LangChain Document Loaders |

---

# 📂 Supported Document Sources

- 🌐 URLs
- 📄 PDF Documents
- 📁 Folder containing PDFs
- 📝 TXT Files

---

# 📁 Project Structure

```text
Final_Product/
│
├── data/
│
├── src/
│   ├── config/
│   │   ├── __init__.py
│   │   └── config.py
│   │
│   ├── document_ingestion/
│   │   ├── __init__.py
│   │   └── document_processor.py
│   │
│   ├── graph_builder/
│   │   ├── __init__.py
│   │   └── graph_builder.py
│   │
│   ├── node/
│   │   ├── __init__.py
│   │   ├── nodes.py
│   │   └── reactnode.py
│   │
│   ├── state/
│   │   ├── __init__.py
│   │   └── rag_state.py
│   │
│   ├── vectorstore/
│   │   ├── __init__.py
│   │   └── vectorstore.py
│   │
│   └── __init__.py
│
├── .gitignore
├── .python-version
├── main.py
├── pyproject.toml
├── requirements.txt
├── streamlit_app.py
├── uv.lock
├── README.md
└── LICENSE
```

---

# 🔄 Workflow

## 1️⃣ Document Ingestion

The system ingests documents from supported sources including:

- URLs
- PDF files
- Folder of PDFs
- TXT files

---

## 2️⃣ Text Chunking

Documents are split into smaller chunks to improve retrieval quality.

---

## 3️⃣ Embedding Generation

Each chunk is converted into dense vector embeddings using a Hugging Face Sentence Transformer model.

---

## 4️⃣ Vector Storage

The generated embeddings are indexed using **FAISS** for efficient similarity search.

---

## 5️⃣ User Query

The user submits a question through the Streamlit interface.

---

## 6️⃣ ReAct Agent

The LangGraph-powered ReAct agent decides which tools to invoke.

Available tools include:

- Document Retriever
- Wikipedia Search

---

## 7️⃣ Response Generation

The selected context is passed to the LLM, which reasons over the retrieved information and generates a grounded response.

---

# 🚀 Getting Started

## 1. Clone the Repository

```bash
git clone https://github.com/coderSubhadeepdeb/Document_Search_RAG.git

cd Document_Search_RAG
```

---

## 2. Create a Virtual Environment

Using **uv**

```bash
uv venv
```

Activate it

### Windows

```bash
.venv\Scripts\activate
```

### Linux/macOS

```bash
source .venv/bin/activate
```

---

## 3. Install Dependencies

Using **uv**

```bash
uv sync
```
or
```bash
uv add -r requirements.txt
```

or using pip

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a `.env` file in the project root.

```env
HUGGINGFACEHUB_API_TOKEN=your_huggingface_api_key
```

> **Never commit your `.env` file to GitHub.**

---

## 5. Run the Application

```bash
streamlit run streamlit_app.py
```

---

# 💬 Example Query

```
What is Machine Learning?
```

The system will:

- Search the indexed documents.
- Retrieve semantically relevant chunks.
- Consult Wikipedia if additional information is required.
- Generate a grounded answer using the LLM.

---

# ⚙️ Configuration

Configuration values can be modified inside:

```
src/config/config.py
```

Examples include:

- LLM model
- Embedding model
- Chunk size
- Chunk overlap
- Default URLs

---

# 🔮 Future Improvements

- 💬 Multi-turn conversation memory
- 🔍 Hybrid Search (BM25 + Dense Retrieval)
- 📖 Source citations with confidence scores
- ⚡ Streaming responses
- 🐳 Docker support
- ☁️ Cloud deployment
- 📂 DOCX and Markdown support
- 🔄 Additional vector database backends (Chroma, Pinecone, Weaviate)

---

# 🤝 Contributing

Contributions are always welcome.

1. Fork the repository.
2. Create a new feature branch.

```bash
git checkout -b feature-name
```

3. Commit your changes.

```bash
git commit -m "Add new feature"
```

4. Push the branch.

```bash
git push origin feature-name
```

5. Open a Pull Request.

---

# 👨‍💻 Author

## Subhadeep Deb

Software Developer | AI Enthusiast | Full Stack Developer

- **GitHub:** https://github.com/coderSubhadeepdeb
- **LinkedIn:** https://www.linkedin.com/in/subhadeepdeb/ 

---

# 📄 License

This project is licensed under the **MIT License**.

See the [LICENSE](LICENSE) file for more information.

---

# 🙏 Acknowledgements

- LangChain
- LangGraph
- Hugging Face
- FAISS
- Streamlit
- Sentence Transformers
- Wikipedia API

---

## ⭐ Support

If you found this project useful, please consider giving it a **Star ⭐** on GitHub.

It helps others discover the project and motivates future development.