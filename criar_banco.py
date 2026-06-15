import sqlite3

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

conexao.commit()

conexao.close()

print("Banco criado com sucesso!")