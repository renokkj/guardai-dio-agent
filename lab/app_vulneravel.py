"""
App de LABORATÓRIO, propositalmente vulnerável, para testar o GuardAI.
NÃO use este código em produção.

Falha: o SQL do login é montado juntando o texto digitado pelo usuário (SQL Injection).
"""
import sqlite3


def criar_banco():
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha TEXT)")
    cur.execute("INSERT INTO usuarios (usuario, senha) VALUES ('admin', 'admin123')")
    cur.execute("INSERT INTO usuarios (usuario, senha) VALUES ('isabelli', 'senha-forte')")
    conn.commit()
    return conn


def login(conn, usuario, senha):
    cur = conn.cursor()
    # VULNERÁVEL: concatena a entrada do usuário direto no SQL
    query = "SELECT * FROM usuarios WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
    cur.execute(query)
    return cur.fetchone() is not None


if __name__ == "__main__":
    conn = criar_banco()
    u = input("Usuário: ")
    s = input("Senha: ")
    print("Login OK" if login(conn, u, s) else "Acesso negado")
