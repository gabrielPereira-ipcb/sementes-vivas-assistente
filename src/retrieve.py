import os
import json
import numpy as np
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.environ["GEMINI_API_KEY"])

#carregar dados de uma vez
embeddings = np.load("artifacts/embeddings.npy")
with open("data/catalogo.json", encoding="utf-8") as f:
    catalogo = json.load(f)

#normalizar os vetores dos produtos
def normalizar(m):
    normas = np.linalg.norm(m, axis = 1, keepdims = True)
    return m / normas

emb_norm = normalizar(embeddings)

def procurar (pergunta, k = 3):
    #transformar a pergunta num vetor
    r = genai.embed_content(
        model="models/gemini-embedding-2",
        content=pergunta,
        task_type="retrieval_query",
    )
    q = np.array(r["embedding"], dtype="float32")
    q = q / np.linalg.norm(q) #normalizar a pergunta

    # similaridade
    sims = emb_norm @ q

    # ficar com os k mais parecidos
    indices = np.argsort(sims)[::-1][:k]
    return [catalogo[i] for i in indices]

# teste rápido quando corres este ficheiro diretamente
if __name__ == "__main__":
    for p in procurar("o que semear em julho, resistente ao calor"):
        print("pergunta: o que semear em julho, resistente ao calor")
        print("-", p["nome"], "|", p["preco"])