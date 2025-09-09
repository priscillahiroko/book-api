# 📚 API de Registro de Livros

API REST desenvolvida em Python com Flask para gerenciamento de biblioteca digital.

## 🚀 Tecnologias Utilizadas

- Python 3.x
- Flask (Framework Web)
- SQLite (Banco de Dados)
- Flask-CORS (Permitir requisições cross-origin)

## 📦 Instalação

1. Clone o repositório
2. Crie um ambiente virtual:
   ```bash
   python -m venv venv
3. Ative o ambiente virtual:

Windows: .\venv\Scripts\activate

Linux/Mac: source venv/bin/activate

Instale as dependências:

pip install Flask flask-cors

▶️ Como Executar
python app.py

A API estará disponível em http://localhost:5000

📖 Endpoints Disponíveis
Método	Endpoint	Descrição
GET	/	Informações da API
GET	/books	Lista todos os livros
GET	/books/<id>	Retorna um livro específico
POST	/books	Adiciona um novo livro
PUT	/books/<id>	Atualiza um livro
DELETE	/books/<id>	Remove um livro

📝 Exemplo de Requisição POST
{
    "title": "Nome do Livro",
    "author": "Autor",
    "year": 2024,
    "genre": "Ficção",
    "isbn": "123-456-789",
    "description": "Descrição do livro"
}

🎯 Funcionalidades

✅ CRUD completo de livros

✅ Banco de dados SQLite

✅ 8 livros pré-cadastrados

✅ Validação de dados

✅ Mensagens de erro descritivas

✅ CORS habilitado

👨‍💻 Autor Priscilla Hiroko Shimada Pito - Desenvolvedor Full Stack