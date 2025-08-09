from typing import List, Optional

from aluno.dto.aluno_out_dto import AlunoOut
from aluno.dto.create_aluno_dto import AlunoCreate
from aluno.dto.update_aluno_dto import AlunoUpdate

class AlunoRepo:
  def __init__(self):
    self._db: List[AlunoOut] = []

  def create(self, data: AlunoCreate) -> AlunoOut:
    if any(a.id == data.id for a in self._db):
        raise ValueError("Aluno já existe")
    aluno = AlunoOut(**data.model_dump())
    self._db.append(aluno)
    return aluno

  def list(self) -> List[AlunoOut]:
    return self._db

  def get(self, aluno_id: int) -> Optional[AlunoOut]:
    return next((a for a in self._db if a.id == aluno_id), None)

  def replace(self, aluno_id: int, data: AlunoCreate) -> Optional[AlunoOut]:
    for i, a in enumerate(self._db):
      if a.id == aluno_id:
        self._db[i] = AlunoOut(**data.model_dump())
        return self._db[i]
    return None

  def update(self, aluno_id: int, data: AlunoUpdate) -> Optional[AlunoOut]:
    aluno = self.get(aluno_id)
    if not aluno:
        return None
    updates = data.model_dump(exclude_unset=True)
    for k, v in updates.items():
        setattr(aluno, k, v)
    return aluno

  def delete(self, aluno_id: int) -> bool:
    aluno = self.get(aluno_id)
    if not aluno:
        return False
    self._db.remove(aluno)
    return True
