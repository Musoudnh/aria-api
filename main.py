from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import time

app = FastAPI(title="Aria API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Health(BaseModel):
    status: str
    time: float

@app.get("/health", response_model=Health)
def health():
    return {"status": "ok", "time": time.time()}

class Ask(BaseModel):
    query: str

@app.post("/aria/ask")
def aria_ask(a: Ask):
    q = a.query.lower()
    if "gross" in q or "gm" in q:
        return {"answer": "Gross margin dipped due to a 2.4% COGS increase on SKUs 1024/1071 and FX headwinds. Try a 1.5% supplier discount and 1% price nudge."}
    if "revenue" in q:
        return {"answer": "Revenue is up ~8.2% MTD driven by volume and price mix; quarter projects +$94k vs plan."}
    if "scenario" in q or "upside" in q or "downside" in q:
        return {"answer": "Upside: +1% price, -0.8% COGS, +2 Sales FTE. I can generate a draft model."}
    if "approve" in q or "approval" in q:
        return {"answer": "You can approve or request changes from the Approvals page."}
    if "report" in q or "deck" in q or "ppt" in q:
        return {"answer": "I can assemble a Monthly Executive Report or Board Deck and export."}
    return {"answer": "I can help with revenue, GM%, cash, anomalies, scenarios, and approvals."}
