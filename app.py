from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from estimate_service import EstimateService
from models import TaskEstimateRequest, TaskEstimateResponse

app = FastAPI(title="AI Time Estimator for Tasks", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

service: Optional[EstimateService] = None


def get_service() -> EstimateService:
    global service
    if service is None:
        try:
            service = EstimateService()
        except RuntimeError as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc
    return service


@app.post("/estimate", response_model=TaskEstimateResponse)
async def estimate_task(payload: TaskEstimateRequest) -> TaskEstimateResponse:
    description = payload.task_description.strip()
    if len(description) < 10:
        raise HTTPException(status_code=400, detail="Task description is too short")

    complexity = payload.complexity.lower()
    if complexity not in {"prototype", "standard", "enhancement", "refactor"}:
        raise HTTPException(
            status_code=400,
            detail="Complexity must be prototype, standard, enhancement, or refactor",
        )

    stack = payload.stack.strip() if payload.stack else None

    svc = get_service()
    return svc.estimate(description=description, complexity=complexity, stack=stack)


@app.get("/")
async def root():
    return {
        "message": "POST /estimate with {task_description, complexity?, stack?}",
        "prompt": "Estimate how long a mid-level developer would take to complete this task.",
    }
