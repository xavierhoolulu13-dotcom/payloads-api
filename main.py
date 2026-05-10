from fastapi import FastAPI
from typing import Dict, Any

app = FastAPI(title="Payloads API")

@app.get("/")
async def root():
    return {"message": "Welcome to the Payloads API", "status": "active"}

@app.post("/payload")
async def receive_payload(payload: Dict[str, Any]):
    """
    Echo back the received payload.
    """
    return {
        "received": True,
        "data": payload,
        "length": len(str(payload))
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
