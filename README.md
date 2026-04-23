Data Extraction Tool (PDF, Word, Excel)

Overview
This project extracts structured data (Name, Email, Phone) from multiple file formats:
- PDF
- Word (.docx)
- Excel (.xlsx)

Features
- Multi-format support
- Regex-based data extraction
- Clean CSV output
- Handles multiple files in a folder

Project Structure
-main.py → main script
-files/ → input files
-output.csv → extracted data

How to Run

```bash
pip install pdfplumber python-docx pandas openpyxl
python main.py
