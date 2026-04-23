import os
import re
import pandas as pd
import pdfplumber
from docx import Document

data = []

# ---------- REGEX FUNCTIONS ----------
def extract_email(text):
    match = re.findall(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", text)
    return match[0] if match else None

def extract_phone(text):
    match = re.findall(r"\+?\d[\d\s\-]{8,15}\d", text)
    return match[0] if match else None

def extract_name(text):
    lines = text.split("\n")
    for line in lines[:5]:  # check top lines
        if len(line.split()) >= 2 and "@" not in line:
            return line.strip()
    return None

# ---------- PDF ----------
def process_pdf(file_path):
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text() or ""
            data.append({
                "file": os.path.basename(file_path),
                "name": extract_name(text),
                "email": extract_email(text),
                "phone": extract_phone(text)
            })

# ---------- DOCX ----------
def process_docx(file_path):
    doc = Document(file_path)
    text = "\n".join([p.text for p in doc.paragraphs])
    data.append({
        "file": os.path.basename(file_path),
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text)
    })

# ---------- EXCEL ----------
def process_excel(file_path):
    df = pd.read_excel(file_path)
    for _, row in df.iterrows():
        row_text = " ".join([str(x) for x in row.values])
        data.append({
            "file": os.path.basename(file_path),
            "name": extract_name(row_text),
            "email": extract_email(row_text),
            "phone": extract_phone(row_text)
        })

# ---------- MAIN ----------
folder = "files"

if not os.path.exists(folder):
    print(" Folder not found")
    exit()

for file in os.listdir(folder):

    print(f"Processing: {file}")

    path = os.path.join(folder, file)

    if file.endswith(".pdf"):
        process_pdf(path)
    elif file.endswith(".docx"):
        process_docx(path)
    elif file.endswith(".xlsx"):
        process_excel(path)

# Save output

df = pd.DataFrame(data)

# Remove empty rows
df = df.dropna(how='all')

# Remove duplicates
df = df.drop_duplicates()

df.to_csv("output.csv", index=False)

print(" Extraction complete. Check output.csv")