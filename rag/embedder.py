'''
embedder.py
Creates embeddings (vector numbers) from text
Used for similarity search
Without this, RAG won't work
'''
import os
import google.generativeai as genai

class Embedder:
    def __init__(self):
        print("Gemini Embedder initialized.")

        # Configure Gemini API
        genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

        # Gemini embedding model
        self.model = "models/embedding-001"

    def embed(self, text: str):
        """
        Convert text into embedding vector using Gemini.
        """
        result = genai.embed_content(
            model=self.model,
            content=text
        )

        return result["embedding"]
