#!/usr/bin/env python3
"""
Standalone medical chatbot document processor using free models.
Usage: python store_index_free.py [pdf_files...]
"""

import os
import sys
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from pypdf import PdfReader
from pinecone import Pinecone, ServerlessSpec
import time

def extract_text_from_pdf(pdf_path):
    """Extract text from a PDF file."""
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

def create_text_chunks(text, chunk_size=1000, chunk_overlap=200):
    """Split text into chunks for processing."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start = end - chunk_overlap
        if start >= len(text):
            break
    return chunks

def initialize_pinecone():
    """Initialize Pinecone client."""
    api_key = os.getenv("PINECONE_API_KEY")
    if not api_key:
        raise ValueError("PINECONE_API_KEY not found in environment variables")
    
    pc = Pinecone(api_key=api_key)
    return pc

def create_free_embeddings():
    """Create embeddings using free Sentence Transformers model."""
    model = SentenceTransformer('all-MiniLM-L6-v2')
    return model

def process_documents_free(pdf_files, index_name="medical-chatbot-free"):
    """Process PDF documents using free models."""
    load_dotenv()
    
    # Check Pinecone API key
    if not os.getenv("PINECONE_API_KEY"):
        print("Error: PINECONE_API_KEY not found in environment variables")
        return
    
    # Initialize Pinecone
    pc = initialize_pinecone()
    
    # Create index if it doesn't exist
    if not pc.has_index(index_name):
        print(f"Creating new index: {index_name}")
        pc.create_index(
            name=index_name,
            dimension=384,  # all-MiniLM-L6-v2 dimension
            metric="cosine",
            spec=ServerlessSpec(
                cloud="aws",
                region="us-east-1"
            )
        )
        # Wait for index to be ready
        while not pc.describe_index(index_name).status['ready']:
            time.sleep(1)
    
    # Get index
    index = pc.Index(index_name)
    
    # Initialize embeddings model
    embeddings_model = create_free_embeddings()
    
    all_chunks = []
    
    # Process each PDF
    for pdf_path in pdf_files:
        print(f"Processing: {pdf_path}")
        text = extract_text_from_pdf(pdf_path)
        chunks = create_text_chunks(text)
        all_chunks.extend([(chunk, pdf_path) for chunk in chunks])
    
    # Process chunks in batches
    batch_size = 32
    for i in range(0, len(all_chunks), batch_size):
        batch = all_chunks[i:i+batch_size]
        texts = [chunk[0] for chunk in batch]
        sources = [chunk[1] for chunk in batch]
        
        # Create embeddings
        embeddings = embeddings_model.encode(texts)
        
        # Prepare vectors for upsert
        vectors = []
        for j, (text, source) in enumerate(batch):
            vectors.append({
                "id": f"chunk_{i+j}",
                "values": embeddings[j].tolist(),
                "metadata": {
                    "text": text,
                    "source": source
                }
            })
        
        # Upsert to Pinecone
        index.upsert(vectors=vectors)
        print(f"Processed batch {i//batch_size + 1}/{(len(all_chunks)-1)//batch_size + 1}")
    
    print(f"✅ Successfully processed {len(all_chunks)} chunks without using OpenAI!")

def main():
    """Main function to process PDFs using free models."""
    # Get PDF files from command line arguments or use default
    if len(sys.argv) > 1:
        pdf_files = sys.argv[1:]
    else:
        # Look for PDF files in data directory
        data_dir = "data"
        if os.path.exists(data_dir):
            pdf_files = [os.path.join(data_dir, f) for f in os.listdir(data_dir) if f.endswith('.pdf')]
        else:
            print("No PDF files specified and no data directory found.")
            return
    
    # Validate PDF files exist
    valid_files = []
    for pdf_file in pdf_files:
        if os.path.exists(pdf_file):
            valid_files.append(pdf_file)
            print(f"Found PDF: {pdf_file}")
        else:
            print(f"Warning: PDF file not found: {pdf_file}")
    
    if not valid_files:
        print("No valid PDF files found to process.")
        return
    
    try:
        process_documents_free(valid_files)
        
    except Exception as e:
        print(f"❌ Error processing documents: {e}")

if __name__ == "__main__":
    main()
