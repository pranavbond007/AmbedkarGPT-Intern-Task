# Ambedkar Speech Q&A System 🎓

A Retrieval-Augmented Generation (RAG) application that allows you to ask questions about Dr. B.R. Ambedkar's speeches using local AI models. Built with LangChain, Ollama, and ChromaDB.

## 🌟 Features

- **Local AI Processing**: Runs entirely on your machine using Ollama
- **Smart Document Search**: Uses vector embeddings for semantic search
- **Context-Aware Answers**: Provides accurate answers based on the speech content
- **Interactive CLI**: Simple command-line interface for asking questions

## 🛠️ Tech Stack

- **LangChain**: Framework for building LLM applications
- **Ollama**: Local LLM runtime (Mistral model)
- **ChromaDB**: Vector database for document storage
- **HuggingFace**: Sentence transformers for embeddings
- **Python 3.10+**

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

1. **Python 3.10 or higher**
   - Download from [python.org](https://www.python.org/downloads/)
   - Verify installation: `python --version`

2. **Ollama**
   - Download from [ollama.ai](https://ollama.ai/)
   - Install the Mistral model (instructions below)

## 🚀 Installation & Setup

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/ambedkar-speech-qa.git
cd ambedkar-speech-qa
```

### Step 2: Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

This will install all necessary packages including:
- LangChain and its components
- Ollama integration
- ChromaDB vector database
- Sentence transformers
- And other required dependencies

### Step 4: Install Ollama & Download Mistral Model

1. **Install Ollama:**
   - Visit [ollama.ai](https://ollama.ai/) and download for your OS
   - Follow the installation instructions

2. **Download Mistral model:**
```bash
   ollama pull mistral
```

3. **Verify Ollama is running:**
```bash
   ollama list
```
   You should see `mistral` in the list.

### Step 5: Add Your Speech Document

Place your speech text file in the project directory and name it `speech.txt`.

**Example structure:**
```
ambedkar-speech-qa/
├── main.py
├── speech.txt          # Your speech document here
├── requirements.txt
└── README.md
```

## 💻 Usage

### Running the Application
```bash
python main.py
```


## 📁 Project Structure
```
ambedkar-speech-qa/
│
├── main.py                 # Main application file
├── speech.txt              # Your speech document (not included)
├── requirements.txt        # Python dependencies
├── README.md              # This file
└── .gitignore             # Git ignore file
```

## 🔧 Configuration

You can modify these parameters in `main.py`:

### Text Splitting
```python
splitter = CharacterTextSplitter(
    separator=".",          # Split at sentences
    chunk_size=1000,       # Characters per chunk
    chunk_overlap=50       # Overlap between chunks
)
```

### Embeddings Model
```python
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
```

### LLM Model
```python
llm = OllamaLLM(model="mistral")  # Change to other Ollama models
```

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError"
**Solution:** Make sure virtual environment is activated and dependencies are installed:
```bash
pip install -r requirements.txt
```

### Issue: "Connection refused" or Ollama errors
**Solution:** Ensure Ollama is running:
```bash
# Start Ollama (if not running)
ollama serve

# In another terminal, verify model is downloaded
ollama list
```

### Issue: "FileNotFoundError: speech.txt"
**Solution:** Make sure `speech.txt` is in the same directory as `main.py`

### Issue: Slow first run
**Solution:** First run downloads the embedding model (~80MB). Subsequent runs will be faster.

### Issue: "KeyboardInterrupt" during import
**Solution:** Don't interrupt the first import. Dependencies are being compiled. Wait 30-60 seconds.

## 🎯 How It Works

1. **Document Loading**: Reads the speech text file
2. **Text Splitting**: Breaks document into manageable chunks
3. **Embeddings Creation**: Converts chunks into numerical vectors
4. **Vector Storage**: Stores embeddings in ChromaDB
5. **Query Processing**: 
   - User asks a question
   - System finds relevant chunks using similarity search
   - Sends context + question to Mistral LLM
   - Returns AI-generated answer based on the speech

## 📊 System Requirements

- **RAM**: 8GB minimum (16GB recommended)
- **Storage**: 2GB for models and dependencies
- **CPU**: Multi-core processor recommended
- **GPU**: Optional (for faster embeddings)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Dr. B.R. Ambedkar for his invaluable speeches
- LangChain for the RAG framework
- Ollama for local LLM capabilities
- HuggingFace for embeddings models

## 📧 Contact

Your Name - [@yourtwitter](https://twitter.com/yourtwitter)

Project Link: [https://github.com/yourusername/ambedkar-speech-qa](https://github.com/yourusername/ambedkar-speech-qa)

---

⭐ If you found this project helpful, please give it a star!