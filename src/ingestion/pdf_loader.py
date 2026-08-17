import re
from pathlib import Path
import fitz

# for extracting the claim id from the pdf file name
def extract_claim_id(pdf_path: Path) -> str:
    match = re.search(r"CLM\d+", str(pdf_path), re.IGNORECASE)  # searches for a claim id like CLM123 in the pdf file path

    if match:
        return match.group(0).upper()  # returns the matched claim id in uppercase, for example: clm123 becomes CLM123
    
    return "UNKNOWN_CLAIM"  # if claim id is not found in the file name, returns UNKNOWN_CLAIM

#extract text from pdf file
def extract_text_from_pdf(pdf_path: Path) -> str:
    text_by_page = []#empty list to store text from each page of the pdf file

    with fitz.open(pdf_path) as document:#opens pdf file using fitz library
        for page_number, page in enumerate(document, start=1):#enumerate help us like if we have 10 pages in the pdf file, it will give us page number from (1,page1),(2,page2)....(10,page10)
            page_text = page.get_text()#to get those text from the pdf file
            text_by_page.append(f"\n {page_number} ---\n{page_text}")#appending page text

    return "\n".join(text_by_page).strip()#returns example: page1 text\npage2 text\npage3 text into one big string and strip() removes any leading or trailing whitespace characters from the final string

