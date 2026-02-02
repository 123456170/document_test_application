# ========================================
# FILE: app.py (Enhanced Version)
# Advanced Document Reader Pro
# ========================================

import gradio as gr
import PyPDF2
from docx import Document
import pandas as pd
import os

def process_document(file):
    """Process uploaded document and extract information"""
    if file is None:
        return "No file uploaded", ""
    
    file_name = file.name
    file_ext = os.path.splitext(file_name)[1].lower()
    
    try:
        if file_ext == ".pdf":
            return extract_pdf_info(file.name)
        elif file_ext == ".docx":
            return extract_docx_info(file.name)
        elif file_ext in [".xlsx", ".xls"]:
            return extract_excel_info(file.name)
        else:
            return "Unsupported file format", ""
    except Exception as e:
        return f"Error processing file: {str(e)}", ""

def extract_pdf_info(file_path):
    """Extract text and metadata from PDF"""
    try:
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            num_pages = len(pdf_reader.pages)
            text = ""
            for page in pdf_reader.pages[:3]:  # Get first 3 pages
                text += page.extract_text()
            return f"PDF Info:\nPages: {num_pages}\n\nContent Preview:\n{text[:500]}...", "PDF processed successfully"
    except Exception as e:
        return f"Error reading PDF: {str(e)}", ""

def extract_docx_info(file_path):
    """Extract text from DOCX"""
    try:
        doc = Document(file_path)
        text = "\n".join([para.text for para in doc.paragraphs[:10]])
        return f"DOCX Info:\nParagraphs: {len(doc.paragraphs)}\n\nContent Preview:\n{text[:500]}...", "DOCX processed successfully"
    except Exception as e:
        return f"Error reading DOCX: {str(e)}", ""

def extract_excel_info(file_path):
    """Extract data from Excel"""
    try:
        df = pd.read_excel(file_path, sheet_name=0)
        return f"Excel Info:\nRows: {len(df)}\nColumns: {len(df.columns)}\n\nColumns: {list(df.columns)}\n\nPreview:\n{df.head().to_string()}", "Excel processed successfully"
    except Exception as e:
        return f"Error reading Excel: {str(e)}", ""

# Create Gradio interface
with gr.Blocks(title="Document Tester") as demo:
    gr.Markdown("# Document Testing Application")
    gr.Markdown("Upload a PDF, DOCX, or Excel file to analyze its content")
    
    with gr.Row():
        file_input = gr.File(label="Upload Document", file_types=[".pdf", ".docx", ".xlsx", ".xls"])
    
    with gr.Row():
        with gr.Column():
            output_text = gr.Textbox(label="Document Analysis", lines=10)
        with gr.Column():
            status_text = gr.Textbox(label="Status")
    
    submit_btn = gr.Button("Process Document")
    submit_btn.click(process_document, inputs=file_input, outputs=[output_text, status_text])

if __name__ == "__main__":
    demo.launch()