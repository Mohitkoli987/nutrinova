"""
Simple RAG System Mock for Health Chatbot
========================================

This is a simplified version that doesn't require sentence-transformers
to avoid dependency issues. It provides basic text-based retrieval.
"""

import os
import pickle
from typing import List, Dict, Tuple
from pathlib import Path
import numpy as np
import re


class SimpleRAGSystem:
    """
    Simple RAG System for health and nutrition chatbot.
    
    This class handles:
    1. Loading and chunking knowledge base documents
    2. Simple keyword-based retrieval (no embeddings)
    3. Retrieving relevant context for user queries
    4. Basic safety filtering for medical questions
    """
    
    def __init__(
        self,
        knowledge_base_dir: str = "nutrition_knowledge",
        chunk_size: int = 500,
        chunk_overlap: int = 50
    ):
        """
        Initialize the simple RAG system.
        
        Args:
            knowledge_base_dir: Directory containing .txt knowledge files
            chunk_size: Size of text chunks for processing
            chunk_overlap: Overlap between chunks
        """
        self.knowledge_base_dir = Path(knowledge_base_dir)
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.documents = []
        self.chunks = []
        self.chunk_sources = []
        
        # Load and process documents
        self.load_documents()
        self.create_chunks()
    
    def load_documents(self):
        """Load all text documents from knowledge base directory."""
        if not self.knowledge_base_dir.exists():
            print(f"Warning: Knowledge base directory {self.knowledge_base_dir} not found.")
            return
        
        for file_path in self.knowledge_base_dir.glob("*.txt"):
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    self.documents.append({
                        'content': content,
                        'source': file_path.name,
                        'path': str(file_path)
                    })
                    print(f"Loaded: {file_path.name}")
            except Exception as e:
                print(f"Error loading {file_path}: {e}")
    
    def create_chunks(self):
        """Create overlapping chunks from documents."""
        for doc in self.documents:
            content = doc['content']
            source = doc['source']
            
            # Split into paragraphs first
            paragraphs = content.split('\n\n')
            
            current_chunk = ""
            for paragraph in paragraphs:
                if len(current_chunk) + len(paragraph) + 2 <= self.chunk_size:
                    current_chunk += paragraph + "\n\n"
                else:
                    if current_chunk.strip():
                        self.chunks.append(current_chunk.strip())
                        self.chunk_sources.append(source)
                    
                    # Start new chunk
                    current_chunk = paragraph + "\n\n"
            
            # Add the last chunk
            if current_chunk.strip():
                self.chunks.append(current_chunk.strip())
                self.chunk_sources.append(source)
        
        print(f"Created {len(self.chunks)} text chunks from {len(self.documents)} documents")
    
    def simple_keyword_search(self, query: str, top_k: int = 3) -> List[Tuple[str, str, float]]:
        """
        Simple keyword-based search for relevant chunks.
        
        Args:
            query: User query
            top_k: Number of top results to return
            
        Returns:
            List of tuples (chunk_text, source, score)
        """
        query_terms = set(query.lower().split())
        query_terms.update([term.strip('.,!?;:') for term in query.lower().split()])
        
        scored_chunks = []
        
        for i, chunk in enumerate(self.chunks):
            chunk_lower = chunk.lower()
            score = 0
            
            # Count matching terms
            for term in query_terms:
                if term in chunk_lower:
                    score += chunk_lower.count(term)
            
            # Boost score for exact phrase matches
            if query.lower() in chunk_lower:
                score += 5
            
            if score > 0:
                scored_chunks.append((chunk, self.chunk_sources[i], score))
        
        # Sort by score and return top_k
        scored_chunks.sort(key=lambda x: x[2], reverse=True)
        return scored_chunks[:top_k]
    
    def retrieve_context(self, query: str, max_context_length: int = 2000) -> str:
        """
        Retrieve relevant context for a query.
        
        Args:
            query: User query
            max_context_length: Maximum length of context to return
            
        Returns:
            Formatted context string
        """
        results = self.simple_keyword_search(query, top_k=5)
        
        if not results:
            return "No relevant information found in the knowledge base."
        
        context_parts = []
        current_length = 0
        
        for chunk, source, score in results:
            chunk_text = f"[From: {source}]\n{chunk}\n\n"
            if current_length + len(chunk_text) <= max_context_length:
                context_parts.append(chunk_text)
                current_length += len(chunk_text)
            else:
                break
        
        return "".join(context_parts).strip()
    
    def is_medical_question(self, query: str) -> bool:
        """
        Simple check if query is medical-related.
        
        Args:
            query: User query
            
        Returns:
            True if medical question, False otherwise
        """
        medical_keywords = [
            'symptom', 'disease', 'illness', 'pain', 'fever', 'cough',
            'diagnosis', 'treatment', 'medication', 'drug', 'prescription',
            'doctor', 'hospital', 'medical', 'condition',
            'therapy', 'surgery', 'infection', 'virus', 'bacteria'
        ]
        
        query_lower = query.lower()
        return any(keyword in query_lower for keyword in medical_keywords)
    
    def get_safety_disclaimer(self) -> str:
        """Get safety disclaimer for medical questions."""
        return """
⚠️ IMPORTANT MEDICAL DISCLAIMER ⚠️
I am an AI assistant and not a medical professional. 
The information provided is for educational purposes only and should not be considered medical advice.

For any medical concerns, please:
- Consult with a qualified healthcare professional
- Seek immediate medical attention for emergencies
- Follow your doctor's prescribed treatment plans

Always prioritize professional medical advice over AI-generated information.
        """
    
    def is_nutrition_related(self, query: str, has_food_context: bool = False) -> bool:
        """
        Check if query is nutrition-related.
        
        Args:
            query: User query
            has_food_context: True if there's recently analyzed food
            
        Returns:
            True if nutrition-related, False otherwise
        """
        nutrition_keywords = [
            'nutrition', 'diet', 'food', 'eat', 'eating', 'calorie', 'protein', 'carb',
            'fat', 'vitamin', 'mineral', 'weight', 'lose', 'gain', 'exercise', 'workout',
            'healthy', 'unhealthy', 'junk', 'balanced', 'meal', 'breakfast', 'lunch',
            'dinner', 'snack', 'water', 'hydration', 'fruit', 'vegetable', 'sugar',
            'salt', 'cholesterol', 'fiber', 'organic', 'natural', 'processed'
        ]
        
        query_lower = query.lower()
        
        # If there's food context, be more lenient
        if has_food_context:
            return True
        
        # Check for nutrition keywords
        return any(keyword in query_lower for keyword in nutrition_keywords)
    
    def format_context_for_llm(self, relevant_docs: List[Tuple[str, str, float]]) -> str:
        """
        Format retrieved documents for LLM consumption.
        
        Args:
            relevant_docs: List of (chunk_text, source, score) tuples
            
        Returns:
            Formatted context string
        """
        if not relevant_docs:
            return "No relevant information found."
        
        context_parts = []
        context_parts.append("Based on the following nutrition and health information:\n")
        
        for i, (chunk, source, score) in enumerate(relevant_docs, 1):
            context_parts.append(f"Source {i} ({source}, relevance: {score:.2f}):")
            context_parts.append(chunk)
            context_parts.append("")
        
        return "\n".join(context_parts)
    
    def get_rag_response_context(
        self,
        user_query: str,
        top_k: int = 3,
        has_food_context: bool = False
    ) -> Tuple[str, bool]:
        """
        Main method to get context for user query with safety check.
        
        Args:
            user_query: User's question
            top_k: Number of documents to retrieve
            has_food_context: True if there's recently analyzed food
            
        Returns:
            Tuple of (formatted_context, is_safe_question)
        """
        # Safety check for medical questions
        if self.is_medical_question(user_query):
            return (
                "⚠️ I cannot provide medical diagnoses or treatment advice. "
                "Please consult a qualified healthcare professional for medical concerns.",
                False
            )
        
        # Check if question is nutrition-related (considering food context)
        if not self.is_nutrition_related(user_query, has_food_context=has_food_context):
            return (
                "I can only answer questions about nutrition, diet, healthy eating, weight management, "
                "hydration, and general wellness. Please ask a question related to these topics.",
                False
            )
        
        # Retrieve relevant context
        relevant_docs = self.simple_keyword_search(user_query, top_k=top_k)
        
        # If no relevant documents found, return message
        if not relevant_docs:
            return (
                "I don't have specific information about that in my knowledge base. "
                "I can help you with questions about balanced diet, weight loss, hydration, "
                "post-junk food recovery, and general nutrition advice.",
                True  # Still safe, just no context
            )
        
        # Format for LLM
        context = self.format_context_for_llm(relevant_docs)
        
        return context, True


def create_rag_system(knowledge_base_dir: str = "nutrition_knowledge") -> SimpleRAGSystem:
    """
    Create and return a simple RAG system instance.
    
    Args:
        knowledge_base_dir: Directory containing knowledge files
        
    Returns:
        SimpleRAGSystem instance
    """
    return SimpleRAGSystem(knowledge_base_dir=knowledge_base_dir)


if __name__ == "__main__":
    # Test the simple RAG system
    rag = create_rag_system()
    
    # Test queries
    test_queries = [
        "What are the benefits of a balanced diet?",
        "How much water should I drink daily?",
        "What are symptoms of vitamin deficiency?"
    ]
    
    for query in test_queries:
        print(f"\nQuery: {query}")
        print("-" * 50)
        context = rag.retrieve_context(query)
        print(context[:500] + "..." if len(context) > 500 else context)
