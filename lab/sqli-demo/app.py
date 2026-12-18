"""
Laboratório INTENCIONALMENTE vulnerável para praticar a skill
`skills/vulnerability-analysis/SKILL.md` com o DIO Agent.

NUNCA rode isso exposto na internet nem use com dados reais.
É só para rodar em localhost, no seu próprio computador.

Como rodar (veja o README.md desta pasta para detalhes do venv):
    python3 -m venv .venv
    .venv/bin/pip install flask
    .venv/bin/python app.py
Depois acesse http://127.0.0.1:5000 no navegador.
"""

import sqlite3

from flask import Flask, request

app = Flask(__name__)
DB_PATH = "lab.db"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)"
    )
    conn.execute(
        "INSERT INTO users SELECT 'admin', 'supersecreta123' "
        "WHERE NOT EXISTS (SELECT 1 FROM users WHERE username = 'admin')"
    )
    conn.commit()
    return conn


LOGIN_FORM = """
<form method="post">
  Usuário: <input name="username"><br>
  Senha: <input name="password" type="password"><br>
  <button type="submit">Entrar</button>
</form>
"""


@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return LOGIN_FORM

    username = request.form.get("username", "")
    password = request.form.get("password", "")

    # Vulnerável de propósito: a consulta é montada juntando (concatenando)
    # o texto digitado pela pessoa direto no SQL.
    query = (
        "SELECT * FROM users WHERE username = '"
        + username
        + "' AND password = '"
        + password
        + "'"
    )

    conn = get_db()
    cursor = conn.execute(query)
    user = cursor.fetchone()
    conn.close()

    if user:
        return f"Login ok: bem-vindo(a), {user[0]}!"
    return "Usuário ou senha inválidos."


if __name__ == "__main__":
    app.run(debug=True)
