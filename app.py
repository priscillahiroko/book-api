from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Permite requisições de outros domínios

# Função para conectar ao banco de dados
def get_db_connection():
    conn = sqlite3.connect('library.db')
    conn.row_factory = sqlite3.Row
    return conn

# Função para inicializar o banco de dados
def init_db():
    conn = get_db_connection()
    
    # Criar tabela de livros se não existir
    conn.execute('''
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            year INTEGER NOT NULL,
            genre TEXT,
            isbn TEXT,
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Verificar se já existem livros
    cursor = conn.execute('SELECT COUNT(*) as count FROM books')
    count = cursor.fetchone()['count']
    
    # Se não houver livros, adicionar exemplos
    if count == 0:
        sample_books = [
            ('1984', 'George Orwell', 1949, 'Ficção Distópica', '978-0-452-28423-4', 
             'Uma das obras mais influentes do século XX, retrata um futuro totalitário.'),
            ('Dom Casmurro', 'Machado de Assis', 1899, 'Romance', '978-85-359-0277-1', 
             'Um dos maiores clássicos da literatura brasileira.'),
            ('O Senhor dos Anéis', 'J.R.R. Tolkien', 1954, 'Fantasia', '978-0-544-00341-5', 
             'Uma épica jornada pela Terra Média.'),
            ('Harry Potter e a Pedra Filosofal', 'J.K. Rowling', 1997, 'Fantasia', '978-0-439-70818-8', 
             'O início da jornada do jovem bruxo.'),
            ('O Pequeno Príncipe', 'Antoine de Saint-Exupéry', 1943, 'Fábula', '978-85-95-08161-6', 
             'Uma história atemporal sobre amor e amizade.'),
            ('Clean Code', 'Robert C. Martin', 2008, 'Tecnologia', '978-0-13-235088-2', 
             'Um guia essencial para escrever código limpo.'),
            ('Python Crash Course', 'Eric Matthes', 2015, 'Tecnologia', '978-1-59327-603-4', 
             'Introdução prática à programação Python.'),
            ('Sapiens', 'Yuval Noah Harari', 2011, 'História', '978-0-06-231609-7', 
             'Uma breve história da humanidade.'),
        ]
        
        for book in sample_books:
            conn.execute(
                'INSERT INTO books (title, author, year, genre, isbn, description) VALUES (?, ?, ?, ?, ?, ?)',
                book
            )
    
    conn.commit()
    conn.close()
    print("✅ Banco de dados inicializado com sucesso!")

# ROTAS DA API

# Rota inicial
@app.route('/')
def home():
    return jsonify({
        'message': 'Bem-vindo à API de Livros!',
        'endpoints': {
            'GET /books': 'Lista todos os livros',
            'GET /books/<id>': 'Retorna um livro específico',
            'POST /books': 'Adiciona um novo livro',
            'PUT /books/<id>': 'Atualiza um livro',
            'DELETE /books/<id>': 'Remove um livro'
        }
    })

# GET - Listar todos os livros
@app.route('/books', methods=['GET'])
def get_books():
    conn = get_db_connection()
    books = conn.execute('SELECT * FROM books ORDER BY created_at DESC').fetchall()
    conn.close()
    
    books_list = []
    for book in books:
        books_list.append({
            'id': book['id'],
            'title': book['title'],
            'author': book['author'],
            'year': book['year'],
            'genre': book['genre'],
            'isbn': book['isbn'],
            'description': book['description'],
            'created_at': book['created_at']
        })
    
    return jsonify({
        'total': len(books_list),
        'books': books_list
    })

# GET - Obter um livro específico
@app.route('/books/<int:id>', methods=['GET'])
def get_book(id):
    conn = get_db_connection()
    book = conn.execute('SELECT * FROM books WHERE id = ?', (id,)).fetchone()
    conn.close()
    
    if book is None:
        return jsonify({'error': 'Livro não encontrado'}), 404
    
    return jsonify({
        'id': book['id'],
        'title': book['title'],
        'author': book['author'],
        'year': book['year'],
        'genre': book['genre'],
        'isbn': book['isbn'],
        'description': book['description'],
        'created_at': book['created_at']
    })

# POST - Adicionar novo livro
@app.route('/books', methods=['POST'])
def add_book():
    new_book = request.get_json()
    
    # Validação básica
    if not new_book.get('title') or not new_book.get('author') or not new_book.get('year'):
        return jsonify({'error': 'Título, autor e ano são obrigatórios'}), 400
    
    title = new_book['title']
    author = new_book['author']
    year = new_book['year']
    genre = new_book.get('genre', '')
    isbn = new_book.get('isbn', '')
    description = new_book.get('description', '')
    
    conn = get_db_connection()
    cursor = conn.execute(
        'INSERT INTO books (title, author, year, genre, isbn, description) VALUES (?, ?, ?, ?, ?, ?)',
        (title, author, year, genre, isbn, description)
    )
    conn.commit()
    
    # Pegar o livro recém criado
    new_id = cursor.lastrowid
    book = conn.execute('SELECT * FROM books WHERE id = ?', (new_id,)).fetchone()
    conn.close()
    
    return jsonify({
        'message': 'Livro adicionado com sucesso!',
        'book': {
            'id': book['id'],
            'title': book['title'],
            'author': book['author'],
            'year': book['year'],
            'genre': book['genre'],
            'isbn': book['isbn'],
            'description': book['description'],
            'created_at': book['created_at']
        }
    }), 201

# PUT - Atualizar livro
@app.route('/books/<int:id>', methods=['PUT'])
def update_book(id):
    updated_book = request.get_json()
    
    conn = get_db_connection()
    book = conn.execute('SELECT * FROM books WHERE id = ?', (id,)).fetchone()
    
    if book is None:
        conn.close()
        return jsonify({'error': 'Livro não encontrado'}), 404
    
    title = updated_book.get('title', book['title'])
    author = updated_book.get('author', book['author'])
    year = updated_book.get('year', book['year'])
    genre = updated_book.get('genre', book['genre'])
    isbn = updated_book.get('isbn', book['isbn'])
    description = updated_book.get('description', book['description'])
    
    conn.execute(
        'UPDATE books SET title = ?, author = ?, year = ?, genre = ?, isbn = ?, description = ? WHERE id = ?',
        (title, author, year, genre, isbn, description, id)
    )
    conn.commit()
    
    # Pegar o livro atualizado
    book = conn.execute('SELECT * FROM books WHERE id = ?', (id,)).fetchone()
    conn.close()
    
    return jsonify({
        'message': 'Livro atualizado com sucesso!',
        'book': {
            'id': book['id'],
            'title': book['title'],
            'author': book['author'],
            'year': book['year'],
            'genre': book['genre'],
            'isbn': book['isbn'],
            'description': book['description'],
            'created_at': book['created_at']
        }
    })

# DELETE - Remover livro
@app.route('/books/<int:id>', methods=['DELETE'])
def delete_book(id):
    conn = get_db_connection()
    book = conn.execute('SELECT * FROM books WHERE id = ?', (id,)).fetchone()
    
    if book is None:
        conn.close()
        return jsonify({'error': 'Livro não encontrado'}), 404
    
    conn.execute('DELETE FROM books WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    
    return jsonify({'message': f'Livro "{book["title"]}" removido com sucesso!'})

# Inicializar o banco quando o servidor iniciar
if __name__ == '__main__':
    print("🚀 Iniciando servidor...")
    init_db()
    print("📚 API de Livros rodando em http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
