# ARQUIVO: test_config.py (na pasta raiz)

import os
from dotenv import load_dotenv
from google import genai
from google.genai.errors import APIError

try:
    # 1. Carrega o .env
    print("Tentando carregar .env...")
    load_dotenv() 

    # 2. Verifica a variável de ambiente (A CHAVE)
    chave_existe = os.getenv("GEMINI_API_KEY")
    if chave_existe:
        print("Chave GEMINI_API_KEY encontrada no ambiente.")
    else:
        print("ERRO: Variável GEMINI_API_KEY não foi carregada.")

    # 3. Tenta inicializar o cliente Gemini (não deve falhar se a chave estiver lá)
    print("Tentando inicializar o cliente Gemini...")
    client = genai.Client()

    print("SUCESSO! O cliente Gemini foi inicializado. Sua configuração está OK.")

except Exception as e:
    print(f"FALHA NO TESTE: Ocorreu um erro fatal durante a inicialização: {e}")