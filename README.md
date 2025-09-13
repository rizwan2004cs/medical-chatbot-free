# Medical Chatbot with Free AI Models 🏥🤖

A **completely free** medical chatbot that works out-of-the-box! Built using free AI models, Pinecone vector database, and Flask. No OpenAI API costs required.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.1.1-green.svg)](https://flask.palletsprojects.com/)
[![Free AI](https://img.shields.io/badge/AI-100%25%20Free-brightgreen.svg)](https://huggingface.co/sentence-transformers)

## 🌟 Features

- 🏥 **Medical document processing** (PDF files)
- 🤖 **AI-powered Q&A** using free Sentence Transformers
- 🔍 **Semantic search** with document references
- 💾 **Vector storage** with Pinecone (free tier)
- 🌐 **Beautiful web interface** built with Flask
- � **100% Free** - No OpenAI API costs!
- ⚡ **Out-of-the-box** - Pre-configured and ready to run

## 🚀 Quick Start (3 Steps!)

### Step 1: Clone & Setup
```bash
git clone https://github.com/sumanu9400/Build-a-Complete-Medical-Chatbot-with-LLMs-LangChain-Pinecone-Flask-AWS-.git
cd Build-a-Complete-Medical-Chatbot-with-LLMs-LangChain-Pinecone-Flask-AWS-
pip install -r requirements.txt
```

### Step 2: Add Your Pinecone API Key
1. Get free Pinecone API key: [https://app.pinecone.io/](https://app.pinecone.io/)
2. Edit `.env` file and replace `your_pinecone_api_key_here` with your actual key

### Step 3: Run!
```bash
# Add PDF files to data/ directory, then:
python store_index_free.py    # Process documents (first time only)
python app_free.py           # Start the chatbot
```

**That's it!** Open `http://localhost:5000` and start chatting! 🎉

## 📋 Detailed Setup

### Environment Setup (Optional)
```bash
# Create virtual environment (recommended)
python -m venv medibot
# Windows:
medibot\Scripts\activate
# Linux/Mac:
source medibot/bin/activate
```

### Dependencies Installation
```bash
pip install -r requirements.txt
```

### API Key Configuration
Edit the `.env` file:
```env
PINECONE_API_KEY=your_actual_pinecone_api_key_here
PINECONE_INDEX_NAME=medical-chatbot-free
FLASK_DEBUG=True
FLASK_PORT=5000
```

## 📚 Usage Instructions

### Adding Medical Documents
1. Place PDF files in the `data/` directory
2. Run document processing:
   ```bash
   python store_index_free.py
   ```

### Starting the Chatbot
```bash
python app_free.py
```
Access at: `http://localhost:5000`

### Clearing Data (Fresh Start)
```bash
python clear_index.py  # Clears all stored data
```

## 🛠️ Project Structure
```
├── app_free.py              # 🌐 Main Flask application
├── store_index_free.py      # 📊 Document processor  
├── clear_index.py           # 🧹 Data cleanup utility
├── requirements.txt         # 📦 Dependencies
├── .env                     # ⚙️ Configuration (included!)
├── templates/
│   └── index.html          # 🎨 Web interface
├── data/                   # 📁 PDF documents folder
│   └── README.md           # 📖 Data instructions
└── README.md               # 📋 This file
```

## 🔧 Technical Details

### Technologies Used
- **🤖 AI Model**: Sentence Transformers (all-MiniLM-L6-v2)
- **💾 Vector DB**: Pinecone (free tier: 1M vectors, 2GB storage)
- **🌐 Web Framework**: Flask
- **📄 PDF Processing**: PyPDF
- **🔧 Environment**: Python-dotenv

### API Requirements
- **Pinecone API Key** (Free tier available): [Get here](https://app.pinecone.io/)
- **No OpenAI key needed** ✅

### System Requirements
- Python 3.8+
- 2GB RAM minimum
- Internet connection (for model download on first run)

## 🚀 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Main chatbot interface |
| `/chat` | POST | Send questions to chatbot |
| `/health` | GET | Health check |

## 📱 Example Usage

### Web Interface
1. Open `http://localhost:5000`
2. Type medical questions like:
   - "What are the symptoms of diabetes?"
   - "How is hypertension treated?"
   - "What causes heart disease?"

### API Usage
```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "What are the symptoms of diabetes?"}'
```

## 🔄 Workflow

1. **📄 Upload PDFs** → Place medical documents in `data/`
2. **🔍 Process** → Run `python store_index_free.py`
3. **🤖 Chat** → Start `python app_free.py`
4. **💬 Ask** → Use web interface at `localhost:5000`

## 🆘 Troubleshooting

### Common Issues:
- **"PINECONE_API_KEY not found"**: Edit `.env` file with your API key
- **"Index does not exist"**: Run `python store_index_free.py` first
- **"No PDFs found"**: Add PDF files to `data/` directory
- **Port 5000 busy**: Change `FLASK_PORT=5001` in `.env`

### Getting Help:
1. Check your Pinecone API key is valid
2. Ensure PDF files are in `data/` directory
3. Run `python clear_index.py` to start fresh
4. Check terminal output for error messages

## 🤝 Contributing

1. Fork the repository
2. Create feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -m 'Add feature'`
4. Push branch: `git push origin feature-name`
5. Submit pull request

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🌟 Star History

If this project helped you, please consider giving it a ⭐!

---

**Made with ❤️ for the medical community** | **100% Free & Open Source** 🆓
# medical-chatbot-free
