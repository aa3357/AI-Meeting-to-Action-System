# AI Meeting-to-Action System

LLM-powered backend that converts unstructured meeting notes into validated, structured action items with owners, priorities, and deadlines.

## Tech Stack

- Python
- FastAPI
- OpenAI API
- LangChain
- Pydantic

## Features

- Multi-step LLM pipeline:
  1. Meeting decomposition (summary, decisions, commitments, follow-ups)
  2. Action extraction
  3. Output refinement and deduplication
- Structured outputs with Pydantic validation
- FastAPI endpoint for programmatic use
- Health check endpoint

## Project Structure

```text
app/
  config.py
  llm_client.py
  main.py
  pipeline.py
  schemas.py
tests/
  test_api.py
```

## Quick Start

1. Create and activate a virtual environment
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Set environment variables:

   ```bash
   copy .env.example .env
   ```

   Then replace `OPENAI_API_KEY` in `.env`.

4. Run API:

   ```bash
   uvicorn app.main:app --reload
   ```

5. Open docs:
   - [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## API

### `POST /v1/meeting-to-actions`

Request body:

```json
{
  "meeting_notes": "Alice will draft the Q3 roadmap by next Friday. Bob will review infra costs. Team agreed to prioritize onboarding fixes."
}
```

Response shape:

```json
{
  "summary": "string",
  "action_items": [
    {
      "title": "Draft Q3 roadmap",
      "owner": "Alice",
      "priority": "high",
      "deadline": "2026-05-01",
      "notes": "Derived from explicit assignment"
    }
  ]
}
```