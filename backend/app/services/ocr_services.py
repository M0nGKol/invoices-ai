import pytesseract
import cv2
import numpy as np
from PIL import Image
from pdf2image import convert_from_path
import tempfile
import os

class OCRService:
    @staticmethod
    def process_image(image: Image.Image) -> Image.Image:
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        img = np.array(image)
        gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
        
        thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)[1]
        
        return Image.fromarray(thresh)
    
    @staticmethod
    def image_to_text(image: Image.Image) -> str:
        processed = OCRService.process_image(image)
        text = pytesseract.image_to_string(
            processed,
            lang="eng+khm",
        )
        return text

    @staticmethod
    def pdf_to_text(pdf_path: str) -> str:
        pages = convert_from_path(pdf_path)
        full_text = ""

        for page in pages:
            full_text += OCRService.image_to_text(page)
            full_text += "\n"
        
        return full_text

