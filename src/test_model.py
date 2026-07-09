import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.environ["GEMINI_API_KEY"])

modelo = genai.GenerativeModel("models/gemma-4-31b-it")   # o MESMO nome que puseste no rag.py
print(modelo.generate_content("Diz olá em português.").text)