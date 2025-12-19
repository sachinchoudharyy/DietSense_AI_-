import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

load_dotenv()

FAISS_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../data/faiss_index")
)

# Prompt template (LangChain Core – correct)
PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template="""
You are a professional AI nutritionist.

Use the following verified nutrition context to provide
a safe, practical, and allergy-aware diet recommendation.

Context:
{context}

User Question:
{question}

Answer clearly and concisely:
"""
)

# LLM (Groq – LLaMA 3)
llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.1-8b-instant",
    temperature=0.2,
)


def get_response_from_query(query: str, k: int = 3) -> str:
    # Load embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    # Load FAISS
    vectorstore = FAISS.load_local(
        FAISS_DIR,
        embeddings,
        allow_dangerous_deserialization=True
    )

    # Retrieve relevant docs
    docs = vectorstore.similarity_search(query, k=k)

    # Merge context
    context = "\n\n".join(doc.page_content for doc in docs)

    # Build prompt
    final_prompt = PROMPT.format(
        context=context,
        question=query
    )

    # Call LLM
    response = llm.invoke(final_prompt)

    return response.content
