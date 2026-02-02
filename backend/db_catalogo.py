# backend/db_catalogo.py
from backend.conexao_mysql import conectar

# -----------------------------
# 1) LISTAR CATEGORIAS
# -----------------------------
def listar_categorias(id_usuario):
    con = conectar()
    cur = con.cursor(dictionary=True)

    try:
        cur.execute("""
            SELECT id_categoria, nome_categoria, icone
            FROM catalogo_categorias
            WHERE id_usuario = %s
            ORDER BY nome_categoria ASC
        """, (id_usuario,))
        dados = cur.fetchall()

    except Exception as e:
        print("Erro ao listar categorias:", e)
        dados = []

    finally:
        cur.close()
        con.close()

    return dados


# -----------------------------
# 2) ADICIONAR CATEGORIA
# -----------------------------
def adicionar_categoria(nome, id_usuario, icone_blob=None):
    con = conectar()
    cur = con.cursor()

    try:
        cur.execute("""
            INSERT INTO catalogo_categorias (nome_categoria, icone, id_usuario)
            VALUES (%s, %s, %s)
        """, (nome, icone_blob, id_usuario))

        con.commit()
        return True

    except Exception as e:
        print("Erro ao adicionar categoria:", e)
        return False

    finally:
        cur.close()
        con.close()


# -----------------------------
# 3) EXCLUIR CATEGORIA
# -----------------------------
def excluir_categoria(id_categoria, id_usuario):
    con = conectar()
    cur = con.cursor()

    try:
        # excluir SOMENTE do usuário logado
        cur.execute("""
            DELETE FROM catalogo_categorias
            WHERE id_categoria = %s AND id_usuario = %s
        """, (id_categoria, id_usuario))

        con.commit()
        return True

    except Exception as e:
        print("Erro ao excluir categoria:", e)
        return False

    finally:
        cur.close()
        con.close()
