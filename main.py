import mysql.connector
from alunos import Aluno

# Conexão com o banco de dados
conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    port="3306",
    password="",
    database="cadastro"
)

# Criando o objeto
aluno = Aluno(conexao)

# Menu principal
while True:

    print("\n===== SISTEMA DE ALUNOS =====")
    print("1 - Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Atualizar curso preferido")
    print("4 - Excluir aluno")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        aluno.cadastrar()

    elif opcao == "2":
        aluno.listar()

    elif opcao == "3":
        aluno.atualizar()

    elif opcao == "4":
        aluno.excluir()

    elif opcao == "5":
        print("Programa encerrado!")
        break

    else:
        print("Opção inválida!")

conexao.close()
