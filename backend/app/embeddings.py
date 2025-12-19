import os
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from utils import load_raw_text_files, split_text_into_chunks

BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../data")
)

RAW_DIR = os.path.join(BASE_DIR, "raw")
FAISS_DIR = os.path.join(BASE_DIR, "faiss_index")


def create_vector_store():
    print("Loading raw nutrition data...")
    raw_text = load_raw_text_files(RAW_DIR)

    print("Splitting into chunks...")
    chunks = split_text_into_chunks(raw_text)

    print("Creating embeddings...")
    embeddings = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    print("Building FAISS index...")
    os.makedirs(FAISS_DIR, exist_ok=True)
    vector_store = FAISS.from_texts(chunks, embeddings)
    vector_store.save_local(FAISS_DIR)

    print("FAISS vector store created successfully.")


if __name__ == "__main__":
    create_vector_store()
