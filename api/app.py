from typing import List
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from src.rag import responder, saudacao

app = FastAPI()

class Turno(BaseModel):
    pergunta: str
    resposta: str

class Pedido(BaseModel):
    pergunta: str
    historico: List[Turno]

"""class Pergunta(BaseModel):
    pergunta: str"""

@app.post("/ask")
def ask(dados: Pedido):
    return responder(dados.pergunta, dados.historico)

_saudacao_cache = None

@app.get("/welcome")
def welcome():
    global _saudacao_cache
    if _saudacao_cache is None:          # só chama o modelo na primeira vez
        _saudacao_cache = saudacao()
    return {"resposta": _saudacao_cache}

app.mount("/", StaticFiles(directory="api/static", html=True), name="static")

