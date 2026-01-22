import sqlite3


def init_db():
    """Inicializa a base de dados e cria a tabela 'cliques' se não existir."""
    conn = sqlite3.connect('cliques.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS cliques (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            botao_identificado TEXT NOT NULL,
            sequencial_dia INTEGER NOT NULL,
            data_hora TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()


if __name__ == '__main__':
    init_db()
    print("Base de dados inicializada com sucesso!")
