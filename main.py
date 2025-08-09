from aluno.controllers.alunos_controller import alunos_router

from fastapi import FastAPI

app = FastAPI()

app.include_router(alunos_router)