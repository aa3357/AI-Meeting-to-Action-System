from langchain_core.messages import HumanMessage, SystemMessage

from app.llm_client import get_llm
from app.schemas import (
    ActionExtraction,
    DecomposedMeeting,
    MeetingActionResponse,
)


DECOMPOSE_SYSTEM_PROMPT = """
You are a meeting analyst.
Break unstructured notes into clean structure:
- summary: one concise paragraph
- decisions: major decisions made
- commitments: explicit promises or assignments
- follow_ups: unresolved questions or next discussions
Only use information present in the notes.
""".strip()


EXTRACT_SYSTEM_PROMPT = """
You are an operations assistant.
Extract actionable tasks from the structured meeting output.
For each task, include:
- title
- owner (if unknown, null)
- priority (high, medium, low)
- deadline (if unknown, null)
- notes (optional rationale)
Do not include non-actionable statements.
""".strip()


REFINE_SYSTEM_PROMPT = """
You are a quality reviewer for project action items.
Improve clarity and remove duplicates while preserving intent.
Keep owners and deadlines if present.
Ensure each task title is concise and starts with a verb.
""".strip()


def _decompose_notes(notes: str) -> DecomposedMeeting:
    llm = get_llm().with_structured_output(DecomposedMeeting)
    return llm.invoke(
        [
            SystemMessage(content=DECOMPOSE_SYSTEM_PROMPT),
            HumanMessage(content=notes),
        ]
    )


def _extract_actions(decomposed: DecomposedMeeting) -> ActionExtraction:
    llm = get_llm().with_structured_output(ActionExtraction)
    return llm.invoke(
        [
            SystemMessage(content=EXTRACT_SYSTEM_PROMPT),
            HumanMessage(content=decomposed.model_dump_json(indent=2)),
        ]
    )


def _refine_actions(extracted: ActionExtraction) -> ActionExtraction:
    llm = get_llm().with_structured_output(ActionExtraction)
    return llm.invoke(
        [
            SystemMessage(content=REFINE_SYSTEM_PROMPT),
            HumanMessage(content=extracted.model_dump_json(indent=2)),
        ]
    )


def run_meeting_to_action_pipeline(meeting_notes: str) -> MeetingActionResponse:
    decomposed = _decompose_notes(meeting_notes)
    extracted = _extract_actions(decomposed)
    refined = _refine_actions(extracted)

    return MeetingActionResponse(
        summary=decomposed.summary,
        action_items=refined.action_items,
    )
