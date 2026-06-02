from fastapi import APIRouter, HTTPException
from app.models.request_model import ExplainRequest
from app.services.ai_engine import explain_code

router = APIRouter()

@router.post('/explain')
async def explain(request: ExplainRequest):
    try:
        explanation = explain_code(request.code, request.language)
        return {'explanation': explanation}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
