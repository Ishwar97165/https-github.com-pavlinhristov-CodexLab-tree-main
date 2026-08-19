from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Codex App")

class CodexRequest(BaseModel):
    prompt: str

class CodexResponse(BaseModel):
    response: str

@app.post("/codex", response_model=CodexResponse)
def codex_endpoint(req: CodexRequest):
    """Placeholder Codex endpoint. Replace the body with your model call."""
    prompt = req.prompt
    # TODO: integrate with a model or service to generate a response
    return CodexResponse(response=f"Echo: {prompt}")

@app.get("/")
def read_root():
    return {"status": "ok", "endpoints": ["/codex (POST)"]}
