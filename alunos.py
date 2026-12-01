class Aluno:

    def __init__(self, conexao):
        self.conexao = conexao
        self.cursor = conexao.cursor()

    # CREATE - Cadastrar aluno
    def cadastrar(self):
        nome = input("Nome: ")
        profissao = input("Profissão: ")
        nascimento = input("Nascimento (AAAA-MM-DD): ")
        sexo = input("Sexo (M/F): ").upper()
        peso = input("Peso: ")
        altura = input("Altura: ")
        nacionalidade = input("Nacionalidade: ")
        curso = input("ID do curso preferido: ")

        sql = """
        INSERT INTO alunos
        (nome, profissao, nascimento, sexo, peso,
        altura, nacionalidade, cursopreferido)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """

        valores = (nome, profissao, nascimento, sexo,
                   peso, altura, nacionalidade, curso)

        self.cursor.execute(sql, valores)
        self.conexao.commit()

        print("Aluno cadastrado com sucesso!")

    # READ - Listar alunos
    def listar(self):
        sql = "SELECT * FROM alunos"

        self.cursor.execute(sql)
        dados = self.cursor.fetchall()

        for aluno in dados:
            print(aluno)

    # UPDATE - Atualizar curso preferido
    def atualizar(self):
        tipo = input("Pesquisar por ID ou Nome? ").lower()

        if tipo == "id":
            identificacao = input("Digite o ID: ")
            coluna = "id"

        elif tipo == "nome":
            identificacao = input("Digite o nome: ")
            coluna = "nome"

        else:
            print("Opção inválida!")
            return

        curso = input("Digite o novo ID do curso: ")

        sql = f"""
        UPDATE alunos
        SET cursopreferido = %s
        WHERE {coluna} = %s
        """

        self.cursor.execute(sql, (curso, identificacao))
        self.conexao.commit()

        if self.cursor.rowcount > 0:
            print("Curso atualizado com sucesso!")
        else:
            print("Aluno não encontrado ou curso já era o mesmo.")

    # DELETE - Excluir aluno
    def excluir(self):
        tipo = input("Pesquisar por ID ou Nome? ").lower()

        if tipo == "id":
            identificacao = input("Digite o ID: ")
            coluna = "id"

        elif tipo == "nome":
            identificacao = input("Digite o nome: ")
            coluna = "nome"

        else:
            print("Opção inválida!")
            return

        sql = f"DELETE FROM alunos WHERE {coluna} = %s"

        self.cursor.execute(sql, (identificacao,))
        self.conexao.commit()

        if self.cursor.rowcount > 0:
            print("Aluno excluído com sucesso!")
        else:
            print("Aluno não encontrado!")
