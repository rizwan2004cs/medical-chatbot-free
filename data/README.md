# Medical PDF Data Directory

📁 **This directory is currently empty and ready for your medical documents.**

## Getting Started:

1. **Add your medical PDF files here** - Place any medical documents you want the chatbot to learn from
2. **Run the indexing script** - Process the documents: `python store_index_free.py`
3. **Start the chatbot** - Launch the web interface: `python app_free.py`

## Supported formats:
- PDF files (.pdf)

## Example files you can add:
- Medical textbooks
- Research papers
- Clinical guidelines
- Medical reference documents
- Patient handbooks
- Drug information sheets

## Processing Command:
```bash
# After adding PDFs to this directory, run:
python store_index_free.py
```

## Individual File Processing:
```bash
# Or specify specific files:
python store_index_free.py data/medical_book.pdf data/clinical_guide.pdf
```

## Note:
- Make sure your Pinecone API key is configured in the `.env` file
- The system uses free AI models, so no OpenAI API key is required
- First-time processing will download the sentence transformer model (~90MB)
