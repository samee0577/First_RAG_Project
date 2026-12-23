### CHUNKING
from langchain_text_splitters import RecursiveCharacterTextSplitter  
from rag_langchain.loader import process_all_pdfs

def split_document(document, chunk_size=1000, chunk_overlap=200):
  #spliting into smaller chunks
  text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=chunk_size,
    chunk_overlap=chunk_overlap,
    length_function=len,
    separators=["\n\n", "\n", " "],
  ) 

  split_docs = text_splitter.split_documents(document)
  prev_page = None
  prev_source = None
  chunk_counter=1

  for chunk in split_docs:
    
    if chunk.metadata["page"] == prev_page and chunk.metadata["source"] == prev_source:
      chunk_counter += 1
    else:
      chunk_counter = 1
      prev_page = chunk.metadata["page"]
      prev_source = chunk.metadata["source"]

    chunk.metadata["chunk_number"] = chunk_counter
    chunk.metadata["chunk_id"] = f"{prev_source}_{prev_page}_{chunk_counter}"

  return split_docs

if __name__ =="__main__":
    pdf_directory = 'data/pdf/' # directory
    all_documents = process_all_pdfs(pdf_directory)
    chunks=split_document(all_documents)
    print(f"Total chunks: {len(chunks)}\n")
    for c in chunks:
        print(f"chunk id: {c.metadata['chunk_id']}")

