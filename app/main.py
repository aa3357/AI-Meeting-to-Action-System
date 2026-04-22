from fastapi import FastAPI, HTTPException

from app.config import settings
from app.pipeline import run_meeting_to_action_pipeline
from app.schemas import MeetingActionResponse, MeetingInput

app = FastAPI(title=settings.app_name, version=settings.app_version)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/v1/meeting-to-actions", response_model=MeetingActionResponse)
def meeting_to_actions(payload: MeetingInput) -> MeetingActionResponse:
    try:
        return run_meeting_to_action_pipeline(payload.meeting_notes)
    except ValueError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(
            status_code=500, detail="Failed to process meeting notes."
        ) from exc
