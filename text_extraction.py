import pdfplumber
import easyocr
from PIL import Image
from io import BytesIO

def pdf_extraction(path):
    """
    Extract texts, tables and text extraction of images from PDF file.

    Parameters:
    path(str): file path

    Returns:
    (str): Text extraction from texts, tables and images concatenated.
    """

    all_text = ""
    text_reader = easyocr.Reader(['en'])
  
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            all_text += page.extract_text() + "\n"

            tables = page.extract_tables()
            if tables:
                for table in tables:
                    text = "Text from table:\n"
                    for row in table:
                        text += "| " + " | ".join(str(cell) for cell in row) + " |\n"
                    all_text += text

            # extraction from images
            for img in page.images:
                
                img_data = img['stream'].get_data()
                image = Image.open(BytesIO(img_data))
                results = text_reader.readtext(image)
                img_text = " ".join([text for (_, text, _) in results])

                if img_text:
                    all_text += f"{img_text}"
        
    return all_text


