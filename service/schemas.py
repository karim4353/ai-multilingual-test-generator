from pydantic import BaseModel
from typing import List, Optional

class GenerateRequest(BaseModel):
    text: str
    lang: Optional[str] = 'en'

class TestCase(BaseModel):
    id: str
    title: str
    given: str
    when: str
    then: str

class GenerateResponse(BaseModel):
    testcases: List[TestCase]
    clarity: dict
