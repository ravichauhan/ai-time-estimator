import json
import os
from typing import Optional

from fastapi import HTTPException
from openai import OpenAI

from models import TaskEstimateResponse
from prompts import build_prompt


class EstimateService:
    def __init__(self) -> None:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY is not set")
        self.client = OpenAI(api_key=api_key)

    def estimate(self, description: str, complexity: str, stack: Optional[str]) -> TaskEstimateResponse:
        prompt = build_prompt(description, complexity, stack)
        try:
            completion = self.client.responses.create(
                model="gpt-4.1-mini",
                input=prompt,
                temperature=0.35,
            )
        except Exception as exc:  # pragma: no cover
            raise HTTPException(status_code=502, detail=str(exc)) from exc

        raw = completion.output[0].content[0].text.strip()
        try:
            payload = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise HTTPException(status_code=502, detail=f"Invalid AI response: {exc}") from exc

        for field in ("estimate_range", "confidence", "summary", "assumptions"):
            if field not in payload:
                raise HTTPException(status_code=502, detail=f"AI response missing '{field}'")

        return TaskEstimateResponse(**payload)
