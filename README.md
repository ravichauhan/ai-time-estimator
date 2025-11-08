# AI Time Estimator for Tasks

Microservice that converts plain task descriptions (e.g., "Build user login page with JWT") into realistic time estimates for a mid-level developer.

## Why It Stands Out
- Gives PMs and freelancers a fast gut-check for planning.
- Enforces structured output (range, confidence, summary, assumptions) so it drops straight into docs or tickets.
- Accepts context such as complexity tags and stack hints without requiring a heavy PM suite.

## Features
- `/estimate` endpoint validates task text, normalizes complexity, and calls OpenAI with the prompt: _"Estimate how long a mid-level developer would take to complete this task."_
- Dedicated service module (`estimate_service.py`) that parses JSON from the model and guarantees required fields.
- CORS enabled by default so dashboards or browser extensions can consume it directly.

## Project Structure
```
ai-time-estimator/
├── app.py               # FastAPI routes + dependency wiring
├── estimate_service.py  # OpenAI integration + validation
├── models.py            # Pydantic request/response schemas
├── prompts.py           # Prompt builder for consistent instructions
├── requirements.txt     # Dependencies
└── README.md            # Documentation
```

## Run Locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export OPENAI_API_KEY=sk-your-key
uvicorn app:app --reload
```

## Example Request
```bash
curl -X POST http://127.0.0.1:8000/estimate \
  -H "Content-Type: application/json" \
  -d '{
        "task_description": "Build user login page with JWT, reset flow, and responsive UI",
        "complexity": "standard",
        "stack": "React + FastAPI"
      }'
```

### Example Response
```json
{
  "estimate_range": "3-4 hours",
  "confidence": "medium",
  "summary": "Covers auth UI, API wiring, and token handling for an existing codebase.",
  "assumptions": "Design assets exist, environment already issues JWT secrets, and no legacy migrations."
}
```

## Future Improvements
- Offer multiple persona presets (junior, senior, pair programming) for broader planning.
- Track historical estimates vs. actuals to fine-tune prompts.
- Provide calendar integration that blocks time directly from the API response.
