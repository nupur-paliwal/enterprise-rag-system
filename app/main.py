from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from app.rag_pipeline import get_rag_chain

app = FastAPI()
rag_chain = get_rag_chain()

class QueryRequest(BaseModel):
    question: str

@app.post("/query-stream")
def query_stream(request: QueryRequest):

    def generate():
        for chunk in rag_chain(request.question):
            yield chunk.content

    return StreamingResponse(generate(), media_type="text/plain")