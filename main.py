import sqlite3

# Aqui nos faz a conexão com o banco de dados
conexao = sqlite3.connect('banco_de_dados.db')
cursor = conexao.cursor()

# aqui nos cria a tabela de usuarios caso ela não exista
cursor.execute('''
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
)
''')

# Aqui nos faz a inserção de um usuário na tabela
def inserir_usuario(nome, email):       # CREATE
    cursor.execute('INSERT INTO usuarios (nome, email) VALUES (?, ?)', (nome, email))
    conexao.commit()

def listar_usuarios():   # READ
    cursor.execute('SELECT * FROM usuarios')
    usuarios = cursor.fetchall()
    return usuarios

def atualizar_usuario(id, nome, email):  # UPDATE
    cursor.execute('UPDATE usuarios SET nome = ?, email = ? WHERE id = ?', (nome, email, id))
    conexao.commit()

def deletar_usuario(id):    # DELETE
    cursor.execute('DELETE FROM usuarios WHERE id = ?', (id,))
    conexao.commit()

conexao.close()     # Aqui nois fecha a conexão com o banco de dados