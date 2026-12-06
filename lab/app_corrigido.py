"""
Versão corrigida do app de laboratório.

Correções:
- Consulta parametrizada: o banco trata a entrada como dado, nunca como parte do SQL.
- Senhas guardadas com hash (PBKDF2 + salt) em vez de texto puro.
- Comparação de hash em tempo constante.
"""
import hashlib
import hmac
import os
import sqlite3


def gerar_hash(senha, salt=None):
    salt = salt or os.urandom(16)
    h = hashlib.pbkdf2_hmac("sha256", senha.encode(), salt, 200_000)
    return salt, h


def criar_banco():
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT UNIQUE, salt BLOB, hash BLOB)")
    for usuario, senha in [("admin", "admin123"), ("isabelli", "senha-forte")]:
        salt, h = gerar_hash(senha)
        cur.execute("INSERT INTO usuarios (usuario, salt, hash) VALUES (?, ?, ?)", (usuario, salt, h))
    conn.commit()
    return conn


def login(conn, usuario, senha):
    cur = conn.cursor()
    # SEGURO: consulta parametrizada com placeholder "?"
    cur.execute("SELECT salt, hash FROM usuarios WHERE usuario = ?", (usuario,))
    linha = cur.fetchone()
    if linha is None:
        return False
    salt, hash_salvo = linha
    _, hash_digitado = gerar_hash(senha, salt)
    return hmac.compare_digest(hash_salvo, hash_digitado)


if __name__ == "__main__":
    conn = criar_banco()
    u = input("Usuário: ")
    s = input("Senha: ")
    print("Login OK" if login(conn, u, s) else "Acesso negado")
