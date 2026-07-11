import sys
import os
from fastapi import UploadFile, File
import shutil
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from eventRetriever import run_retrieval_across_books
import inspect

print("Function loaded from:")
print(inspect.getfile(run_retrieval_across_books))
app = FastAPI(title="ARTEM API")
UPLOAD_FOLDER = os.path.join(BASE_DIR, "data_books")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "ARTEM API Running 🚀"}


class QueryRequest(BaseModel):
    query: str

@app.post("/upload")
async def upload_json(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "success": True,
        "message": "Dataset uploaded successfully",
        "filename": file.filename
    }
@app.post("/retrieve")
def retrieve(request: QueryRequest):

    print("========== API HIT ==========")
    print("Query:", request.query)
    print("Using vigilance:", [1.0, 0.99, 0.995, 0.98])
    
    BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    result = run_retrieval_across_books(
        query=request.query,
        data_root=os.path.join(BASE_DIR, "data_root"),
        n=20,
        vigilance_threshold=[1.0,0.80,0.80,0.75],
        max_retrievals=5,
        network_path=os.path.join(BASE_DIR, "network_save_path")
    )
    print("RESULT =", result)
    return {
        "success": True,
        "results": result
    }
class ChatRequest(BaseModel):
    question: str


@app.post("/chat")
def chat(request: QueryRequest):
    query = request.query.lower()

    dataset_entities = [
    "alice",
    "bob",
    "charlie"
    ]

    contains_entity = any(
        entity in query
        for entity in dataset_entities
    )

    event_keywords = [
        "where",
        "when",
        "chapter",
        "event",
        "met",
        "library",
        "lab",
        "seminar",
        "project",
        "report"
    ]

    contains_keyword = any(
        keyword in query
        for keyword in event_keywords
    )

    is_event_query = contains_entity and contains_keyword
    # ---------- ARTEM ----------
    result = run_retrieval_across_books(
        query=request.query,
        data_root=os.path.join(BASE_DIR, "data_root"),
        n=20,
        vigilance_threshold=[1.0,0.80,0.80,0.75],
        max_retrievals=5,
        network_path=os.path.join(BASE_DIR, "network_save_path")
    )

    book = list(result.values())[0]
    retrieval = book["retrieval_results"][0]
    best = retrieval["results"]["highest_scoring_event"]

    score = 0

    if best:
        score = best["retrieval_info"]["primary_score"]

    print("Best Score =", score)

    # ---------- ARTEM Answer ----------
    if is_event_query and best:

        return {
            "source": "ARTEM",
            "answer": f"""
Chapter : {best['chapter']}

Date : {', '.join(best['time'])}

Location : {best['spaces']}

Entities : {best['entities']}

Description :
{best['content']}
""",
            "event": best
        }

    # ---------- GROQ ----------
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": request.query
            }
        ]
    )

    return {
        "source": "Groq",
        "answer": response.choices[0].message.content
    }