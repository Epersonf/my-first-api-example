
from typing import Optional

from pydantic import BaseModel


class AlunoUpdate(BaseModel):
  nome: Optional[str] = None
  idade: Optional[int] = None
  curso: Optional[str] = None