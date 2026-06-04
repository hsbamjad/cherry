import sys
try:
    import pypdf
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pypdf"])
    import pypdf

def convert_pdf_to_text(pdf_path, txt_path):
    with open(pdf_path, 'rb') as f:
        reader = pypdf.PdfReader(f)
        text = ''
        for page in reader.pages:
            text += page.extract_text() + '\n'
            
    with open(txt_path, 'w', encoding='utf-8') as f:
        f.write(text)

if __name__ == "__main__":
    pdf_path = "1-s2.0-S221242922502379X-main.pdf"
    txt_path = "extracted_text.txt"
    convert_pdf_to_text(pdf_path, txt_path)
    print("Conversion complete.")
