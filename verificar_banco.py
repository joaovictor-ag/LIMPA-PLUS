import sqlite3

conexao = sqlite3.connect("database/limpa.db")

cursor = conexao.cursor()

cursor.execute("SELECT * FROM chamados")

dados = cursor.fetchall()

print(dados)

conexao.close()