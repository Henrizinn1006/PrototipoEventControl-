import mysql.connector

def conectar():
    try:
        con = mysql.connector.connect(
            host="localhost",
            user="root" ,               # coloque o usuario do seu MySQL
            password="Ghost1006", # coloque a senha do MySQL
            database="atelie_eventos",  # coloque o nome do seu banco
            port="3306"
        )
        return con
    except mysql.connector.Error as erro:
        print("Erro ao conectar ao MySQL:", erro)
        return None