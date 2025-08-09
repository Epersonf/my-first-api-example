from aluno.aluno_repo import AlunoRepo


_repo = AlunoRepo()

def get_aluno_repo() -> AlunoRepo:
  return _repo
