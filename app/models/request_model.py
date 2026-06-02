from pydantic import BaseModel
from typing import Optional

class ExplainRequest(BaseModel):
    code: str
    language: Optional[str] = 'auto'
