import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import io
import os
from django.conf import settings

# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe' 
# Uncomment and configure the above line if Tesseract is not in system PATH

def extract_text_from_pdf(pdf_path):
    text = ""
    try:
        # Open PDF
        doc = fitz.open(pdf_path)
        
        # 1. Try standard text extraction
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            text += page.get_text()
            
        # 2. If standard text extraction yields very little text, it might be a scanned PDF.
        # Fallback to OCR.
        if len(text.strip()) < 100:  
            ocr_text = ""
            for page_num in range(len(doc)):
                page = doc.load_page(page_num)
                # Render page to an image (pixmap)
                pix = page.get_pixmap(dpi=300)
                img_data = pix.tobytes("png")
                img = Image.open(io.BytesIO(img_data))
                # Perform OCR
                try:
                    ocr_text += pytesseract.image_to_string(img)
                except pytesseract.TesseractNotFoundError:
                    # Log or handle missing tesseract installation gracefully
                    ocr_text += "[OCR Failed: Tesseract not installed]\n"
            
            if len(ocr_text.strip()) > len(text.strip()):
                text = ocr_text
                
        doc.close()
    except Exception as e:
        print(f"Error processing PDF {pdf_path}: {e}")
        
    return text.strip()
