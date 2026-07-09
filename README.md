---
title: Sementes Vivas - Assistente de Cultivo
emoji: 🌱
colorFrom: green
colorTo: yellow
sdk: docker
app_port: 7860
pinned: false
---

# 🌱 Assistente de Cultivo — Sementes Vivas

Protótipo de um assistente conversacional (RAG) sobre o catálogo público da
Sementes Vivas. O utilizador pergunta o que quer cultivar e recebe
recomendações de variedades biológicas, com base nas descrições reais dos produtos.

## Como funciona
- **Scraping** do catálogo (requests + BeautifulSoup)
- **Embeddings** com a API do Google
- **Retrieval** por similaridade de cosseno (numpy)
- **Geração** das respostas com o Gemini
- **Backend** em FastAPI, **frontend** em HTML

Projeto pessoal, para fins de demonstração.
