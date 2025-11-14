import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "livraria.db"

def conectar():
    # detecta e cria arquivo DB na pasta sqlite_version
    return sqlite3.connect(str(DB_PATH))


# FUNÇÃO QUE CRIA TODAS AS TABELAS

def criar_tabelas():
    con = conectar()
    cur = con.cursor()

    # Tabela das livrarias
    cur.execute("""
        CREATE TABLE IF NOT EXISTS livrarias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            categoria TEXT NOT NULL,
            ativo INTEGER NOT NULL
        );
    """)

    # Tabela dos livros
    cur.execute("""
        CREATE TABLE IF NOT EXISTS livros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            preco REAL NOT NULL,
            categoria TEXT NOT NULL,
            livraria_id INTEGER,
            FOREIGN KEY (livraria_id) REFERENCES livrarias(id)
        );
    """)

    # Tabela de avaliações
    cur.execute("""
        CREATE TABLE IF NOT EXISTS avaliacoes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        leitor TEXT NOT NULL,
        nota INTEGER NOT NULL,
        livraria_id INTEGER NOT NULL,
        FOREIGN KEY (livraria_id) REFERENCES livrarias(id)
        );
    """)

    con.commit()
    con.close()



# MOSTRAR CONTEÚDO DO BANCO

def mostrar_conteudo_banco():
    con = conectar()
    cur = con.cursor()

    print("\n==== TABELA LIVRARIAS ====")
    for row in cur.execute("SELECT * FROM livrarias"):
        print(row)

    print("\n==== TABELA LIVROS ====")
    for row in cur.execute("SELECT * FROM livros"):
        print(row)

    print("\n==== TABELA AVALIACOES ====")
    for row in cur.execute("SELECT * FROM avaliacoes"):
        print(row)

    con.close()