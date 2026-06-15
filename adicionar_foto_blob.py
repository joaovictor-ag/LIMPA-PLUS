import sqlite3

conexao = sqlite3.connect("database/limpa.db")
cursor = conexao.cursor()

cursor.execute("""
ALTER TABLE chamados
ADD COLUMN foto_blob BLOB
""")

conexao.commit()
conexao.close()

print("Coluna criada com sucesso!")