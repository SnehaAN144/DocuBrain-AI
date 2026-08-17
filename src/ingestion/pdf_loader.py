import re
from pathlib import Path
import fitz
import pymupdf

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
# this function might give like thisdata/processed/extracted_text/CLM2024001847/01_Claim_Form_CLM2024001847.txt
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

# Combine all extracted text files belonging to the same claim into one text file
def combine_claim_texts(processed_dir: Path) -> list[Path]: 

    # Defines the directory containing the extracted text files grouped by claim ID
    extracted_text_dir = processed_dir / "extracted_text"

    # Defines the directory where the combined claim text files will be stored
    combined_output_dir = processed_dir / "combined_claims"

    # Creates the combined output directory if it does not already exist
    combined_output_dir.mkdir(parents=True, exist_ok=True)

    # Creates an empty list to store the paths of all combined claim text files
    combined_files = []

    # Checks if the extracted text directory does not exist
    if not extracted_text_dir.exists():

        # Prints a message showing that the extracted text directory was not found
        print(f"No extracted text folder found in {extracted_text_dir}")

        # Returns the empty list because there is no extracted text to combine
        return combined_files
    
    # Finds all claim directories inside the extracted text directory and sorts them
    claim_dirs = sorted(path for path in extracted_text_dir.iterdir() if path.is_dir())

    # Checks if no claim directories were found
    if not claim_dirs:

        # Prints a message showing that no claim folders were found
        print(f"No Claim folders found in {extracted_text_dir}")

        # Returns the empty list because there are no claims to combine
        return combined_files
    
    # Loops through each claim directory
    for claim_dir in claim_dirs:

        # Finds all text files belonging to the current claim and sorts them
        text_files = sorted(claim_dir.glob("*.txt"))

        # Skips the claim if it does not contain any text files
        if not text_files:
            continue

        # Creates the output file path using the claim ID as the file name
        output_path = combined_output_dir / f"{claim_dir.name}.txt"

        # Checks if the combined claim text file already exists
        if output_path.exists():

            # Prints a message showing that the claim text was already combined
            print(f"Skipping already combined claim text: {output_path}")

            # Adds the existing output file path to the list
            combined_files.append(output_path)

            # Continues to the next claim
            continue

        # Creates the initial content of the combined file with the claim ID
        combined_parts = [f"CLAIM ID: {claim_dir.name}"]

        # Loops through each extracted text file belonging to the current claim
        for text_file in text_files:

            # Keeps the extracted text of each document separated from other documents
            document_text = text_file.read_text(encoding="utf-8")

            # Adds a document header and its extracted text to the combined content
            combined_parts.append(
                "\n".join(
                    [
                        "",                         # Adds an empty line before the document section
                        "=" * 80,                    # Adds a separator line for readability
                        f"DOCUMENT: {text_file.stem}", # Adds the document name as a header
                        "=" * 80,                    # Adds another separator line
                        document_text,               # Adds the extracted text of the document
                    ]
                )
            )

        # Combines all document sections and writes them into the claim text file
        output_path.write_text("\n".join(combined_parts).strip(), encoding="utf-8")

        # Adds the newly created combined file path to the list
        combined_files.append(output_path)

        # Prints a message showing that the combined claim text was created
        print(f"Combined claim text created: {output_path}")

    # Returns the list of all combined claim text file paths
    return combined_files 