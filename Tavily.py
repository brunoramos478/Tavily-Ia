

import os
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("tavily")


while True:
  search_pesquise = input('Olá o que dejesa?: ').lower()
  if search_pesquise in ['sair', 'encerrar', 'exit', 'fechar']:
    print('Até logo!')
    break

  else:
    tavily_client = TavilyClient(api_key=api_key)
    response = tavily_client.search(search_pesquise, include_answer=True)
    print('Chatbot🤖:',response['answer'])