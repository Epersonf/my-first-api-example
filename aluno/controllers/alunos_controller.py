from typing import List
from fastapi import APIRouter, Depends, HTTPException

from aluno.aluno_deps import get_aluno_repo
from aluno.aluno_repo import AlunoRepo
from aluno.dto.aluno_out_dto import AlunoOut
from aluno.dto.create_aluno_dto import AlunoCreate
from aluno.dto.update_aluno_dto import AlunoUpdate

alunos_router = APIRouter(prefix="/alunos", tags=["alunos"])

@alunos_router.post("", response_model=AlunoOut, status_code=201)
def criar_aluno(payload: AlunoCreate, repo: AlunoRepo = Depends(get_aluno_repo)):
  try:
    return repo.create(payload)
  except ValueError as e:
    raise HTTPException(status_code=400, detail=str(e))

@alunos_router.get("", response_model=List[AlunoOut])
def listar_alunos(repo: AlunoRepo = Depends(get_aluno_repo)):
  return repo.list()

@alunos_router.get("/{aluno_id}", response_model=AlunoOut)
def obter_aluno(aluno_id: int, repo: AlunoRepo = Depends(get_aluno_repo)):
  aluno = repo.get(aluno_id)
  if not aluno:
    raise HTTPException(status_code=404, detail="Aluno não encontrado")
  return aluno

@alunos_router.put("/{aluno_id}", response_model=AlunoOut)
def substituir_aluno(aluno_id: int, payload: AlunoCreate, repo: AlunoRepo = Depends(get_aluno_repo)):
  aluno = repo.replace(aluno_id, payload)
  if not aluno:
    raise HTTPException(status_code=404, detail="Aluno não encontrado")
  return aluno

@alunos_router.patch("/{aluno_id}", response_model=AlunoOut)
def atualizar_aluno(aluno_id: int, payload: AlunoUpdate, repo: AlunoRepo = Depends(get_aluno_repo)):
  aluno = repo.update(aluno_id, payload)
  if not aluno:
    raise HTTPException(status_code=404, detail="Aluno não encontrado")
  return aluno

@alunos_router.delete("/{aluno_id}", status_code=204)
def deletar_aluno(aluno_id: int, repo: AlunoRepo = Depends(get_aluno_repo)):
  if not repo.delete(aluno_id):
    raise HTTPException(status_code=404, detail="Aluno não encontrado")
