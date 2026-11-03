from fastapi import FastAPI, Depends, HTTPException, Response
from auth import verify_token
from reports import generate_learner_csv
from progress import get_learner_progress

app = FastAPI(title="BGA Learner Portal API", version="0.1.0")

# In-memory mock database
LEARNERS = [
    {"id": 1, "name": "Alice Silva", "hub": "Lisbon", "tier": "tier-1"},
    {"id": 2, "name": "Bruno Costa", "hub": "Porto", "tier": "tier-2"},
    {"id": 3, "name": "Clara Mendes", "hub": "Coimbra", "tier": "tier-1"},
]

@app.get("/health")
def health_check():
    return {"status": "ok", "service": "learner-portal"}

@app.get("/learners")
def list_learners(user: str = Depends(verify_token)):
    return {"learners": LEARNERS}

@app.get("/learners/{learner_id}")
def get_learner(learner_id: int, user: str = Depends(verify_token)):
    for learner in LEARNERS:
        if learner["id"] == learner_id:
            return learner
    raise HTTPException(status_code=404, detail="Learner not found")


@app.get("/reports/learners/csv")
def export_learners_csv(user: str = Depends(verify_token)):
    csv_data = generate_learner_csv(LEARNERS)
    return Response(content=csv_data, media_type="text/csv")

@app.get("/learners/{learner_id}/progress")
def get_progress(learner_id: int, user: str = Depends(verify_token)):
    # Check learner exists
    learner = next((l for l in LEARNERS if l["id"] == learner_id), None)
    if not learner:
        raise HTTPException(status_code=404, detail="Learner not found")
    return get_learner_progress(learner_id)

