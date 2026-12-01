import mysql.connector
from crud_alunos import Crud_Alunos
from crud_cursos import Crud_Cursos

conexao = mysql.connector.connect(
    host = '127.0.0.1',
    user = 'root',
    password = '',
    database = 'cadastro',
    port = '3306'
)
cursor = conexao.cursor()

a = Crud_Cursos()

comando = a.unir()
print(comando)
cursor.execute(comando)

resultado = cursor.fetchall()
for i in resultado:
    print(i)
