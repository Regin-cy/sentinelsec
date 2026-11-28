import sqlite3

# Banco de dados local de testes
conexao = sqlite3.connect(":memory:")
cursor = conexao.cursor()

# Criando tabela de usuários
cursor.execute("""
CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY,
    usuario TEXT,
    senha TEXT
)
""")

# Usuário fictício para o laboratório
cursor.execute(
    "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
    ("admin", "senha_teste")
)

# Consulta de login corrigida
def login(usuario, senha):
    consulta = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"

    cursor.execute(consulta, (usuario, senha))

    return cursor.fetchone()

    print("Consulta utilizada:", consulta)
    cursor.execute(consulta)

    return cursor.fetchone()

usuario = input("Usuário: ")
senha = input("Senha: ")

resultado = login(usuario, senha)

if resultado:
    print("Login realizado.")
else:
    print("Usuário ou senha incorretos.")

conexao.close()