import faiss
import numpy as np

def initialize_vector_store():
    # Target dimension for standard sentence-transformers (768-dim)
    dimension = 768
    
    # Initialize a flat L2 distance FAISS index
    index = faiss.IndexFlatL2(dimension)
    print(f"Initialized FAISS index with dimension: {dimension}")
    
    # Save the empty index to disk as a placeholder file
    faiss.write_index(index, "rag_pipeline/abb_domain_faiss.index")
    print("Saved blank FAISS index to rag_pipeline/abb_domain_faiss.index")

if __name__ == "__main__":
    initialize_vector_store()