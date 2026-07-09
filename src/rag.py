import os
import sys
import google.generativeai as genai
import re
from dotenv import load_dotenv
from src.retrieve import procurar          # reutiliza a Fase 3
from datetime import datetime

load_dotenv()
genai.configure(api_key=os.environ["GEMINI_API_KEY"])
modelo = genai.GenerativeModel("models/gemini-3.1-flash-lite")

PEDIDOS_MAIS_OPCOES = re.compile(
    r"\b(mais|outr[oa]s?|outras|todos|todas)\b.*\b(op[cç][aã]o|op[cç][oõ]es|produtos?|variedades?|tomates?|sementes?)\b",
    re.IGNORECASE,
)

def responder(pergunta, historico=None, k=4):
    historico = historico or []

    consulta = pergunta
    if historico:
        ultimo = historico[-1]
        consulta = f"{ultimo.pergunta} {ultimo.resposta} {pergunta}"

    if PEDIDOS_MAIS_OPCOES.search(pergunta):
        k = max(k, 15)

    candidatos = procurar(consulta, k=k)
    contexto = "\n".join(
        f"- {p['nome']} ({p['preco']}): {p['descricao']}" for p in candidatos
    )

    conversa_texto = ""
    for t in historico:
        conversa_texto += f"Cliente: {t.pergunta}\nAssistente: {t.resposta}\n"

    prompt = f"""És o assistente de cultivo da Sementes Vivas, uma empresa de sementes biológicas e biodinâmicas.
Responde em português de Portugal, de forma simpática e breve (2-4 frases).
Baseia-te apenas nos produtos listados abaixo. NÃO recomendes à força: só sugere variedades quando fizerem mesmo sentido para a pergunta. Se for uma conversa geral ou nada encaixar, responde na mesma de forma útil, sem empurrar produtos.

Produtos disponíveis:
{contexto}

Conversa até agora:
{conversa_texto}

Nova pergunta do cliente: {pergunta}

Escreve a tua resposta final entre <resposta> e </resposta>.
Depois, entre <produtos> e </produtos>, escreve os nomes EXATOS dos produtos acima que valha a pena recomendar, separados por ';'. Se nenhum encaixar, escreve apenas: nenhum."""

    bruto = modelo.generate_content(prompt).text

    m_resp = re.search(r"<resposta>(.*?)</resposta>", bruto, re.DOTALL)
    resposta = m_resp.group(1).strip() if m_resp else bruto.strip()

    m_prod = re.search(r"<produtos>(.*?)</produtos>", bruto, re.DOTALL)
    escolhidos = []
    if m_prod:
        nomes = [n.strip() for n in m_prod.group(1).split(";")]   # nomes escolhidos, sem espaços
        for p in candidatos:
            if p["nome"] in nomes:
                escolhidos.append(p)

    return {"resposta": resposta, "produtos": escolhidos}

MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho",
         "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]

def estacao(mes):
    if mes in (3, 4, 5): return "primavera"
    if mes in (6, 7, 8): return "verão"
    if mes in (9, 10, 11): return "outono"
    return "inverno"

def saudacao():
    agora = datetime.now()
    mes = MESES[agora.month - 1]
    prompt = f"""És o assistente de cultivo da Sementes Vivas.
Escreve uma saudação MUITO curta (1 frase, no máximo duas) para quem acaba de abrir o site.
Estamos em {mes} ({estacao(agora.month)}). Menciona a estação de forma leve, com um toque de humor simpático.
No fim, convida a pessoa a perguntar o que quer cultivar.
Escreve a saudação final entre as etiquetas <resposta> e </resposta>."""
    bruto = modelo.generate_content(prompt).text
    match = re.search(r"<resposta>(.*?)</resposta>", bruto, re.DOTALL)
    return match.group(1).strip() if match else bruto.strip()


if __name__ == "__main__":
    pergunta = " ".join(sys.argv[1:]) or "o que posso semear em julho?"
    resultado = responder(pergunta)
    print("\n" + resultado["resposta"] + "\n")
    print("Produtos sugeridos:")
    for p in resultado["produtos"]:
        print(" -", p["nome"], "|", p["preco"], "|", p["url"])