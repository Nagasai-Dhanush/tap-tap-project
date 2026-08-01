from fastapi import FastAPI
from pydantic import BaseModel

from app.workflow import AutonomousCodingWorkflow

app = FastAPI(title="Autonomous Coding Agent API")


class RequestPayload(BaseModel):
    prompt: str
    provider: str | None = None


class ResponsePayload(BaseModel):
    status: str
    summary: str
    code: str
    tests: list[str]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/run", response_model=ResponsePayload)
def run_agent(payload: RequestPayload) -> ResponsePayload:
    workflow = AutonomousCodingWorkflow(provider=payload.provider)
    result = workflow.run(payload.prompt)
    return ResponsePayload(
        status=result["status"],
        summary=result["summary"],
        code=result["code"],
        tests=result["tests"],
    )
