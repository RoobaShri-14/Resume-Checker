from pypdf import PdfReader
def extract_text(pdf_doc):  # tp extract the raw text from the input pdf
    try:
        
        pdf = PdfReader(pdf_doc)
        
        raw_text = ''
        for indext,page in enumerate(pdf.pages):
            # get by index respective pages in pdf
            text = page.extract_text() # To get only text from each pages
            if text: # if by  pages contains text it will get added to raw text
                raw_text += text
        return raw_text
    except Exception as e: # error for unprocessed file
        return f"Error in extracting text"
    