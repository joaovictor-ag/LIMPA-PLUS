from flask import Flask, render_template, request, redirect, send_file
import sqlite3
import random
import os
from werkzeug.utils import secure_filename
from openpyxl import Workbook

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chamado")
def chamado():
    return render_template("chamado.html")

@app.route("/informacoes")
def informacoes():
    return render_template("informacoes.html")

@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/salvar_chamado", methods=["POST"])
def salvar_chamado():

    print("ENTROU NA ROTA SALVAR_CHAMADO")

    protocolo = f"LIMPA-{random.randint(10000,99999)}"

    nome = request.form["nome"]
    email = request.form["email"]
    local = request.form["local"]
    categoria = request.form["categoria"]
    descricao = request.form["descricao"]

    imagem = request.files.get("imagem")

    nome_imagem = ""

    if imagem and imagem.filename != "":

        nome_imagem = (
            protocolo +
            "_" +
            secure_filename(imagem.filename)
        )

        imagem.save(
            os.path.join(
                app.config["UPLOAD_FOLDER"],
                nome_imagem
            )
        )

    conexao = sqlite3.connect("database/limpa.db")

    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO chamados
        (
            protocolo,
            nome,
            email,
            local,
            categoria,
            descricao,
            imagem
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        protocolo,
        nome,
        email,
        local,
        categoria,
        descricao,
        nome_imagem
    ))

    print("Chamado salvo:", protocolo)

    conexao.commit()
    conexao.close()

    return redirect("/chamado")

@app.route("/admin")
def admin():

    conexao = sqlite3.connect("database/limpa.db")
    cursor = conexao.cursor()

    # Pesquisa
    protocolo = request.args.get("protocolo", "")

    if protocolo:
        cursor.execute("""
            SELECT
                id,
                protocolo,
                nome,
                local,
                categoria,
                status,
                data_abertura,
                imagem
            FROM chamados
            WHERE protocolo LIKE ?
            ORDER BY id DESC
        """, (f"%{protocolo}%",))
    else:
        cursor.execute("""
            SELECT
                id,
                protocolo,
                nome,
                local,
                categoria,
                status,
                data_abertura,
                imagem
            FROM chamados
            ORDER BY id DESC
        """)

    chamados = cursor.fetchall()

    # Dashboard
    cursor.execute(
        "SELECT COUNT(*) FROM chamados"
    )
    total = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM chamados WHERE status='Aberto'"
    )
    abertos = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM chamados WHERE status='Em análise'"
    )
    analise = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM chamados WHERE status='Resolvido'"
    )
    resolvidos = cursor.fetchone()[0]

    conexao.close()

    return render_template(
        "admin.html",
        chamados=chamados,
        total=total,
        abertos=abertos,
        analise=analise,
        resolvidos=resolvidos
    )

@app.route("/alterar_status/<int:id>", methods=["POST"])
def alterar_status(id):

    novo_status = request.form["status"]

    conexao = sqlite3.connect("database/limpa.db")
    cursor = conexao.cursor()

    cursor.execute(
        "UPDATE chamados SET status = ? WHERE id = ?",
        (novo_status, id)
    )

    conexao.commit()
    conexao.close()

    return redirect("/admin")

@app.route("/exportar_excel")
def exportar_excel():

    conexao = sqlite3.connect("database/limpa.db")
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT
            protocolo,
            nome,
            email,
            local,
            categoria,
            descricao,
            status,
            data_abertura
        FROM chamados
        ORDER BY id DESC
    """)

    chamados = cursor.fetchall()

    conexao.close()

    wb = Workbook()
    ws = wb.active

    ws.title = "Chamados"

    ws.append([
        "Protocolo",
        "Nome",
        "Email",
        "Local",
        "Categoria",
        "Descrição",
        "Status",
        "Data"
    ])

    for chamado in chamados:
        ws.append(chamado)

    arquivo = "relatorio_chamados.xlsx"

    wb.save(arquivo)

    return send_file(
        arquivo,
        as_attachment=True
    )

if __name__ == "__main__":
    app.run(debug=True)