import requests
import json

BASE_URL = "http://localhost:5000"

def test_api():
    print("🧪 Testando API de Livros\n")
    
    # 1. Testar rota inicial
    print("1. Testando rota inicial...")
    response = requests.get(f"{BASE_URL}/")
    print(f"Status: {response.status_code}")
    print(f"Resposta: {json.dumps(response.json(), indent=2)}\n")
    
    # 2. Listar todos os livros
    print("2. Listando todos os livros...")
    response = requests.get(f"{BASE_URL}/books")
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Total de livros: {data['total']}")
    print(f"Primeiro livro: {data['books'][0]['title'] if data['books'] else 'Nenhum'}\n")
    
    # 3. Adicionar um novo livro
    print("3. Adicionando novo livro...")
    new_book = {
        "title": "The Pragmatic Programmer",
        "author": "David Thomas",
        "year": 2019,
        "genre": "Tecnologia",
        "description": "Um guia para se tornar um programador melhor"
    }
    response = requests.post(f"{BASE_URL}/books", json=new_book)
    print(f"Status: {response.status_code}")
    print(f"Resposta: {json.dumps(response.json(), indent=2)}\n")
    
    # 4. Buscar livro específico
    print("4. Buscando livro ID 1...")
    response = requests.get(f"{BASE_URL}/books/1")
    print(f"Status: {response.status_code}")
    print(f"Livro: {response.json()['title']}\n")
    
    print("✅ Todos os testes concluídos!")

if __name__ == "__main__":
    test_api()
