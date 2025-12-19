import os
from langchain_text_splitters import RecursiveCharacterTextSplitter

def load_raw_text_files(data_dir: str) -> str:
    """
    Loads all .txt files from data/raw and merges them into one string.
    """
    texts = []
    if not os.path.exists(data_dir):
        return ""

    for file in os.listdir(data_dir):
        if file.endswith(".txt"):
            with open(os.path.join(data_dir, file), "r", encoding="utf-8") as f:
                texts.append(f.read())

    return "\n\n".join(texts)


def split_text_into_chunks(
    text: str,
    chunk_size: int = 1000,
    chunk_overlap: int = 200
):
    """
    Splits text into overlapping chunks for embeddings.
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    return splitter.split_text(text)
