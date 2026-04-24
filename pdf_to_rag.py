#!/usr/bin/env python3
"""
PDF to RAG System Converter
Convert PDF files to text format for nutrition knowledge base
"""

import os
import sys
from pathlib import Path
import pdfplumber
import PyPDF2
from typing import List, Dict

def extract_text_pdfplumber(pdf_path: str) -> str:
    """Extract text using pdfplumber (better for tables and formatting)"""
    text = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n\n"
    except Exception as e:
        print(f"pdfplumber error: {e}")
        return ""
    return text

def extract_text_pypdf2(pdf_path: str) -> str:
    """Extract text using PyPDF2 (fallback method)"""
    text = ""
    try:
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n\n"
    except Exception as e:
        print(f"PyPDF2 error: {e}")
        return ""
    return text

def clean_text(text: str) -> str:
    """Clean and format extracted text for RAG system"""
    if not text:
        return ""
    
    # Remove excessive whitespace
    text = ' '.join(text.split())
    
    # Add paragraph breaks (every 300 chars for readability)
    cleaned_text = ""
    for i in range(0, len(text), 300):
        chunk = text[i:i+300]
        if i + 300 < len(text):
            # Try to break at sentence end
            last_period = chunk.rfind('. ')
            if last_period > 200:  # Don't make chunks too small
                chunk = chunk[:last_period + 1]
        cleaned_text += chunk + "\n\n"
    
    return cleaned_text.strip()

def process_pdf(pdf_path: str, output_dir: str = "nutrition_knowledge") -> bool:
    """Convert PDF to text file for RAG system"""
    
    # Check if file exists
    if not os.path.exists(pdf_path):
        print(f"Error: PDF file not found: {pdf_path}")
        return False
    
    # Create output directory if it doesn't exist
    Path(output_dir).mkdir(exist_ok=True)
    
    print(f"Processing PDF: {pdf_path}")
    
    # Try extraction methods
    text = extract_text_pdfplumber(pdf_path)
    if not text:
        text = extract_text_pypdf2(pdf_path)
    
    if not text:
        print("Error: Could not extract text from PDF")
        return False
    
    # Clean text
    cleaned_text = clean_text(text)
    
    # Generate output filename
    pdf_name = Path(pdf_path).stem
    output_file = os.path.join(output_dir, f"{pdf_name}.txt")
    
    # Save text file
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(cleaned_text)
        print(f"Success! Text saved to: {output_file}")
        print(f"Extracted {len(cleaned_text)} characters")
        return True
    except Exception as e:
        print(f"Error saving file: {e}")
        return False

def main():
    """Main function to process PDF files"""
    if len(sys.argv) < 2:
        print("Usage: python pdf_to_rag.py <pdf_file_path>")
        print("Example: python pdf_to_rag.py nutrition_guide.pdf")
        return
    
    pdf_path = sys.argv[1]
    
    if process_pdf(pdf_path):
        print("\nPDF successfully converted!")
        print("Restart your app with: python3 app.py")
        print("The new knowledge will be automatically loaded.")
    else:
        print("\nFailed to convert PDF")

if __name__ == "__main__":
    main()
