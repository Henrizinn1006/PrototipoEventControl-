import re
import smtplib
from email.mime.text import MIMEText
from backend.conexao_mysql import conectar
import random
from datetime import datetime, timedelta


# -----------------------------------------
# 1️⃣ CADASTRAR USUÁRIO
# -----------------------------------------
def cadastrar_usuario(nome, email, senha, confirmar):
    if not all([nome, email, senha, confirmar]):
        return "⚠️ Preencha todos os campos."

    if senha != confirmar:
        return "❌ As senhas não coincidem."

    if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        return "❌ Email inválido."

    con = conectar()
    cur = con.cursor()

    try:
        cur.execute("SELECT * FROM usuarios WHERE email = %s OR nome = %s", (email, nome))
        if cur.fetchone():
            return "⚠️ Email ou nome de usuário já cadastrado."

        cur.execute(
            "INSERT INTO usuarios (nome, email, senha) VALUES (%s, %s, %s)",
            (nome, email, senha)
        )
        con.commit()
        return "✅ Usuário cadastrado com sucesso!"

    except Exception as e:
        return f"Erro ao cadastrar: {e}"

    finally:
        cur.close()
        con.close()


# -----------------------------------------
# 2️⃣ LOGIN
# -----------------------------------------
def validar_login(nome, senha):
    if not nome or not senha:
        return None

    con = conectar()
    cur = con.cursor(dictionary=True)  # << importante: dictionary=True

    cur.execute("SELECT * FROM usuarios WHERE nome = %s AND senha = %s", (nome, senha))
    usuario = cur.fetchone()

    cur.close()
    con.close()

    # se encontrou, retorna dict com infos principais
    if usuario:
        return {
            "id_usuario": usuario["id_usuario"],
            "nome": usuario["nome"],
            "email": usuario["email"]
        }

    return None


# -----------------------------------------
# 3️⃣ RECUPERAR SENHA (SEM LIMITES)
# -----------------------------------------
def recuperar_senha(email):
    if not email:
        return "Digite seu email cadastrado."

    con = conectar()
    cur = con.cursor()

    cur.execute("SELECT id_usuario FROM usuarios WHERE email = %s", (email,))
    resultado = cur.fetchone()

    if not resultado:
        cur.close()
        con.close()
        return "❌ Email não encontrado."

    id_usuario = resultado[0]

    # Sempre gera um novo código
    codigo = random.randint(100000, 999999)
    expira_em = datetime.now() + timedelta(minutes=15)

    # Atualiza código no banco sem limite
    cur.execute("""
        UPDATE usuarios
        SET codigo_recuperacao = %s, expira_em = %s
        WHERE id_usuario = %s
    """, (codigo, expira_em, id_usuario))
    con.commit()

    cur.close()
    con.close()

    # -------- ENVIAR EMAIL --------
    remetente = "eventmaster78@gmail.com"
    senha_email = "vfyl kuqg jcne vjem"

    assunto = "Código de Recuperação - EventMaster"
    corpo = f"""
Olá!

Seu código de recuperação é:

🔐 {codigo}

Ele expira em 15 minutos.

Equipe EventMaster
"""

    msg = MIMEText(corpo)
    msg["Subject"] = assunto
    msg["From"] = remetente
    msg["To"] = email

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(remetente, senha_email)
            smtp.send_message(msg)

        return "✅ Código de recuperação enviado!"
    except Exception as e:
        return f"Erro ao enviar email: {e}"


# -----------------------------------------
# 4️⃣ VERIFICAR CÓDIGO
# -----------------------------------------
def verificar_codigo(email, codigo_digitado):
    con = conectar()
    cur = con.cursor()

    cur.execute("""
        SELECT codigo_recuperacao, expira_em
        FROM usuarios
        WHERE email = %s
    """, (email,))
    dados = cur.fetchone()

    if not dados:
        return "❌ Email não encontrado."

    codigo_salvo, expira_em = dados

    if codigo_salvo is None:
        return "❌ Nenhum código foi gerado."

    # Verificar expiração
    if datetime.now() > expira_em:
        return "❌ Código expirado."

    # Comparar códigos
    if str(codigo_digitado) != str(codigo_salvo):
        return "❌ Código inválido."

    return "OK"


# -----------------------------------------
# 5️⃣ SALVAR NOVA SENHA
# -----------------------------------------
def definir_nova_senha(email, nova_senha):
    con = conectar()
    cur = con.cursor()

    cur.execute("""
        UPDATE usuarios
        SET senha = %s, codigo_recuperacao = NULL, expira_em = NULL
        WHERE email = %s
    """, (nova_senha, email))

    con.commit()
    cur.close()
    con.close()

    return "Senha atualizada com sucesso!"

