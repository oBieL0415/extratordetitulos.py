"""instale as bibliotecas necessárias"""
pip install requests beautifulsoup4

# web_scraper_hacker_news.py

import requests
from bs4 import BeautifulSoup

def raspar_titulos_hackernews(url):
    """
    Busca e exibe os títulos das notícias da página inicial do Hacker News (Conteúdo estático).
    """
    print(f"Tentando acessar: {url}")
    
    # Simular um navegador
    headers = {
        'User-Agent': 'Mozilla/5.0'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status() # Lança erro para códigos 4xx/5xx
        
        sopa = BeautifulSoup(response.text, 'html.parser') 
        
        # O Hacker News tem seus títulos de postagens dentro de uma tag <a> com a classe 'titlelink'
        titulos = sopa.find_all('a', class_='titlelink')
        
        print("\n--- 30 Títulos de Notícias Encontrados ---")
        if titulos:
            for i, titulo in enumerate(titulos, 1):
                print(f"{i}. {titulo.text.strip()}")
        else:
            print("Nenhum título foi encontrado com a classe esperada.")
            
    except requests.exceptions.RequestException as e:
        print(f"Erro ao acessar a página: {e}")
    
# --- Execução do programa ---

# URL que usa HTML estático e que sabemos a estrutura:
URL_ALVO = "https://news.ycombinator.com/" 
raspar_titulos_hackernews(URL_ALVO)
