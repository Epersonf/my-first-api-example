from typing import Optional
from pydantic import BaseModel

class AlunoBase(BaseModel):
    nome: str
    idade: int
    curso: Optional[str] = None
