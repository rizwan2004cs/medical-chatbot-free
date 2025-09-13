#!/usr/bin/env python3
"""
Script to delete the Pinecone index and start fresh.
Usage: python clear_index.py
"""

import os
from dotenv import load_dotenv
from pinecone import Pinecone

def clear_pinecone_index():
    """Delete the Pinecone index to start fresh."""
    load_dotenv()
    
    # Check if API key is set
    if not os.getenv("PINECONE_API_KEY"):
        print("Error: PINECONE_API_KEY not found in environment variables")
        return
    
    try:
        # Initialize Pinecone
        pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
        
        # Delete both possible indexes
        indexes_to_delete = ["medical-chatbot-free", "medical-chatbot"]
        
        for index_name in indexes_to_delete:
            if pc.has_index(index_name):
                print(f"Deleting index: {index_name}")
                pc.delete_index(index_name)
                print(f"✅ Successfully deleted index: {index_name}")
            else:
                print(f"Index '{index_name}' does not exist.")
        
        # List remaining indexes
        indexes = pc.list_indexes().names()
        if indexes:
            print(f"Remaining indexes: {indexes}")
        else:
            print("✅ All indexes cleared - ready for fresh start!")
            
    except Exception as e:
        print(f"❌ Error deleting index: {e}")

if __name__ == "__main__":
    clear_pinecone_index()
