import os
import json
import numpy as np
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.environ["GEMINI_API_KEY"])

#ler catalogo
with open("data/catalogo.json", encoding="utf-8") as f:
    catalogo = json.load(f)

#o que resumior num vetor
def texto_do_produto(p):
    return f"{p['nome']}. {p['descricao']}"


#criar embedding
vetores = []
for p in catalogo:
    resposta = genai.embed_content(
        model = "models/gemini-embedding-2",
        content = texto_do_produto(p),
        task_type = "retrieval_document",
    )
    vetores.append(resposta["embedding"])
    print("embed:", p ["nome"])

#guardar tudo

vetores = np.array(vetores, dtype="float32")
os.makedirs("artifacts" , exist_ok=True)
np.save("artifacts/embeddings.npy", vetores)
print("Guardado. Forma da matris: ", vetores.shape)


