import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from pinecone import Pinecone
import numpy as np

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Initialize components
def initialize_free_chatbot():
    """Initialize the chatbot components using free models."""
    try:
        # Initialize Pinecone
        pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
        index = pc.Index("medical-chatbot-free")
        
        # Initialize embedding model
        embeddings_model = SentenceTransformer('all-MiniLM-L6-v2')
        
        return index, embeddings_model
    except Exception as e:
        print(f"Error initializing chatbot: {e}")
        return None, None

# Initialize chatbot
pinecone_index, embeddings_model = initialize_free_chatbot()

def search_documents(query, top_k=3):
    """Search for relevant documents using free models."""
    if not pinecone_index or not embeddings_model:
        return []
    
    # Create embedding for the query
    query_embedding = embeddings_model.encode([query])[0].tolist()
    
    # Search in Pinecone
    results = pinecone_index.query(
        vector=query_embedding,
        top_k=top_k,
        include_metadata=True
    )
    
    return results.matches

def generate_simple_response(query, context_docs):
    """Generate a simple response without LLM."""
    if not context_docs:
        return "I'm sorry, I couldn't find relevant information in the medical documents to answer your question."
    
    # Extract relevant text
    relevant_texts = []
    for doc in context_docs:
        if 'metadata' in doc and 'text' in doc['metadata']:
            relevant_texts.append(doc['metadata']['text'][:200])
    
    response = f"Based on the medical documents, here are relevant excerpts for your question '{query}':\n\n"
    for i, text in enumerate(relevant_texts, 1):
        response += f"{i}. {text}...\n\n"
    
    response += "\nNote: This is a basic search result. For detailed medical advice, please consult with healthcare professionals."
    
    return response

@app.route('/')
def index():
    """Render the main page."""
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat requests using free models."""
    try:
        data = request.get_json()
        question = data.get('question', '')
        
        if not question:
            return jsonify({'error': 'No question provided'}), 400
        
        if not pinecone_index or not embeddings_model:
            return jsonify({'error': 'Chatbot not initialized'}), 500
        
        # Search for relevant documents
        context_docs = search_documents(question)
        
        # Generate response
        answer = generate_simple_response(question, context_docs)
        
        # Prepare sources
        sources = []
        for doc in context_docs:
            if 'metadata' in doc and 'text' in doc['metadata']:
                sources.append(doc['metadata']['text'][:150] + "...")
        
        return jsonify({
            'answer': answer,
            'sources': sources[:3]  # Limit to top 3 sources
        })
        
    except Exception as e:
        return jsonify({'error': f'Error: {str(e)}'}), 500

@app.route('/health')
def health():
    """Health check endpoint."""
    return jsonify({'status': 'healthy', 'model': 'free'})

if __name__ == '__main__':
    port = int(os.getenv('FLASK_PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(host='0.0.0.0', port=port, debug=debug)
