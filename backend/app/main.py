from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from app.rag_pipeline import get_response_from_query

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class RecommendRequest(BaseModel):
    symptoms: str
    allergies: str


@app.post("/recommend")
def recommend(data: RecommendRequest):
    query = (
        f"I have {data.symptoms}. "
        f"I am allergic to {data.allergies}. "
        f"What diet should I follow?"
    )

    recommendation = get_response_from_query(query)

    return {
        "input": query,
        "recommendation": recommendation
    }
