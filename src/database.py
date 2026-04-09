import os
import sqlite3

BASE_DIR = os.getcwd()
DB_PATH = os.path.join(BASE_DIR, "dados", "medicamentos.db")

def get_connection(db_path: str = DB_PATH) -> sqlite3.Connection:
    """Cria a conexão com o banco e garante que a pasta existe."""
    dirname = os.path.dirname(db_path)
    if dirname:
        os.makedirs(dirname, exist_ok=True)

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row


    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA journal_mode = WAL")

    return conn

def inicializar_banco(db_path: str = DB_PATH) -> None:
    """Cria a tabela se ela não existir."""
    with get_connection(db_path) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS medicamentos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                dose TEXT NOT NULL,
                horario TEXT NOT NULL,
                tomado INTEGER NOT NULL DEFAULT 0
            )
        """)
