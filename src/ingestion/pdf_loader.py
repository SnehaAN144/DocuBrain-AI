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

# Process PDFs
# data/processed/extracted_text/CLM2024001847/01_Claim_Form_CLM2024001847.txt
def process_pdfs(raw_dir: Path, processed_dir: Path) -> list[Path]:
    processed_dir.mkdir(parents=True, exist_ok=True)#process the directories if they don't exist
    text_output_dir = processed_dir / "extracted_text" # Creates a separate directory inside processed for storing extracted text files
    pdf_files = sorted(raw_dir.rglob("*.pdf"))# Finds all PDF files inside the raw directory and its subdirectories, then sorts them
    output_files = []# Creates an empty list to store the paths of all generated text files

    if not pdf_files:# Checks if no PDF files were found in the raw directory
        print(f"No PDF files found in {raw_dir}")  # Prints a message showing that no PDF files were found
        return output_files# Returns the empty list because there are no PDFs to process
    
    for pdf_path in pdf_files:# Loops through each PDF file found in the raw directory
        # Group each PDF output by the claim id found in the path
        claim_id = extract_claim_id(pdf_path) # Extracts the claim ID from the PDF file path
        claim_output_dir = text_output_dir / claim_id# Creates a separate output directory for each claim ID
        claim_output_dir.mkdir(parents=True, exist_ok=True)# Creates the claim output directory if it does not already exist

        output_path = claim_output_dir / f"{pdf_path.stem}.txt"# Creates the output text file path using the original PDF file name

        if output_path.exists():# Checks if the text file has already been extracted
            print(f"Skipping already extracted PDF: {pdf_path.name} ({claim_id})")# Prints a message showing that the PDF was already processed
            output_files.append(output_path)# Adds the existing output file path to the list
            continue# Continues to the next PDF file
        
        extract_text = extract_text_from_pdf(pdf_path)# Extracts all text from the current PDF file
        output_path.write_text(extract_text, encoding="utf-8") # Writes the extracted text into the output text file using UTF-8 encoding
        output_files.append(output_path)# Adds the newly created output file path to the list

        print(f"Processed: {pdf_path.name} ({claim_id})")        # Prints a message showing that the PDF was successfully processed
        print(f"Saved text to: {output_path}")# Prints the location where the extracted text was saved
    
    return output_files# Returns the list of all extracted text file paths