
class Crud_Cursos:
    def __init__(self):
        pass

    def escolher_tabela(self):
        print('''Escolha a tabela:
        1 - Alunos
        2 - Cursos
        ''')

        escolha = int(input('Qual tabela deseja acessar? '))

        if escolha == 1:
            return 'alunos'
        elif escolha == 2:
            return 'cursos'

    def colunas(self):
        lista = []

        tabela = self.tabela

        if tabela == 'alunos':
            colunas = [
                'alunos.id', 'alunos.nome', 'alunos.profissao', 'alunos.nascimento', 'alunos.sexo', 'alunos.peso', 'alunos.altura', 'alunos.nacionalidade'
            ]

            visualizacao = [
                'id', 'nome', 'profissao', 'nascimento','sexo', 'peso', 'altura', 'nacionalidade'
            ]

        else:
            colunas = [
                'cursos.id', 'cursos.nome', 'cursos.carga', 'cursos.ano'
            ]

            visualizacao = ['id', 'nome', 'carga', 'ano']

        while True:
            for i, j in enumerate(visualizacao, start=1):
                print(f'{i} - {j}')

            escolha = int(input('Qual coluna deseja visualizar? '))

            if 1 <= escolha <= len(colunas):
                visualizacao.pop(escolha - 1)
                string = colunas.pop(escolha - 1)
                lista.append(string)

            continuar = int(input('''Deseja adicionar mais uma coluna?
            1 - Sim
            2 - Não
            '''))

            if continuar == 2:
                break

        lista = ','.join(lista)
        return lista

    def where(self):
        criterios = []

        tabela = self.tabela

        if tabela == 'alunos':
            colunas = [
                'alunos.id', 'alunos.nome', 'alunos.profissao', 'alunos.nascimento', 'alunos.sexo', 'alunos.peso', 'alunos.altura', 'alunos.nacionalidade'
            ]

            visualizacao = [
                'id', 'nome', 'profissao', 'nascimento', 'sexo', 'peso', 'altura', 'nacionalidade'
            ]

        else:
            colunas = [
                'cursos.id', 'cursos.nome', 'cursos.carga', 'cursos.ano'
            ]

            visualizacao = ['id', 'nome', 'carga', 'ano']

        lista_de_operadores = ['=', '>', '<']

        while True:
            for i, j in enumerate(visualizacao, start=1):
                print(f'{i} - {j}')

            escolha = int(input('Qual coluna deseja utilizar como validação? '))

            if 1 <= escolha <= len(colunas):
                visualizacao.pop(escolha - 1)
                string = colunas.pop(escolha - 1)
                criterios.append(string)

                operador = int(input('''Qual o critério:
                1 - Igual
                2 - Maior que
                3 - Menor que
                '''))

                criterio = lista_de_operadores[operador - 1]
                criterios.append(criterio)

                valor_da_operacao = input('Qual o valor para comparação: ')

                if valor_da_operacao.isalpha():
                    valor_da_operacao = f"'{valor_da_operacao}'"

                criterios.append(valor_da_operacao)

            continuar = int(input('''Deseja adicionar mais uma condição?
            1 - Sim
            2 - Não
            '''))

            if continuar == 1:
                escolha = int(input('''Qual critério deseja utilizar?
                1 - AND
                2 - OR
                '''))

                if escolha == 1:
                    criterios.append('and')
                else:
                    criterios.append('or')
            else:
                break

        lista = ' '.join(criterios)
        return lista

    def unir(self):
        self.tabela = self.escolher_tabela()

        visualizar = self.colunas()
        criterio = self.where()

        query = f'SELECT {visualizar} FROM {self.tabela} WHERE {criterio};'

        return query

crud_cursos = Crud_Cursos()
print(crud_cursos.unir())
