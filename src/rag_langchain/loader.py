from langchain_core.documents import Document
from pathlib import Path
import pymupdf

###  LOADING PDF FILES
def load_pdf(file):
    page_list = []
    source = Path(file).name
    file_type = "pdf"
    with pymupdf.open(file) as doc:
        for page in doc:

            page_number = page.number # Page numbers start from 0 in PyMuPDF
            content = page.get_text()

            if type(content) != str:  # Only add pages that have content
                raise Exception(f"Page {page_number} in {source} is empty or could not be read.")
            if not content.strip():
                continue  # Skip empty pages

            page_list.append(Document(page_content=content, metadata={"source": source, "file_type": file_type, "page": page_number}))
    
    return page_list
    
###  PARSING INTO DOCUMENTS

def process_all_pdfs(pdf_directory):
    #process all pdfs in directory
    all_documents=[]
    pdf_dir=Path(pdf_directory)
    pdf_files= list(pdf_dir.glob("**/*.pdf"))

    print(f"found {len(pdf_files)} pdf files to process")

    for pdf_file in pdf_files:
        print(f"processing {pdf_file.name}")
        try:
            pages = load_pdf(pdf_file)

            all_documents.extend(pages)
            print(f"loaded {len(pages)} pages from {pdf_file.name}\n")
        except Exception as e:
            print(f"error processing {pdf_file.name}: {e}")

    print(f"total document loaded {len(all_documents)}")
    return all_documents


if __name__ == "__main__":
    pdf_directory = 'data/pdf/' # directory
    pdf_file  = 'data/pdf/Retrieval-Augmented_Generation_RAG.pdf' # single file  

    # Load all PDFs in the directory
    all_documents = process_all_pdfs(pdf_directory)
    print(f"Total documents loaded from directory: {len(all_documents)}")