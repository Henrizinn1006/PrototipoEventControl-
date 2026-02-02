# backend/db_itens.py
from backend.conexao_mysql import conectar

# -----------------------------
# 1) LISTAR ITENS DE UMA CATEGORIA
# -----------------------------
def listar_itens(id_categoria, id_usuario):
    con = conectar()
    cur = con.cursor(dictionary=True)

    try:
        cur.execute("""
            SELECT id_item, nome_item, abreviacao, quantidade_total,
                   quantidade_disponivel, imagem
            FROM catalogo_itens
            WHERE id_categoria = %s AND id_usuario = %s
            ORDER BY nome_item ASC
        """, (id_categoria, id_usuario))
        return cur.fetchall()

    except Exception as e:
        print("Erro ao listar itens:", e)
        return []

    finally:
        cur.close()
        con.close()


# -----------------------------
# 2) ADICIONAR ITEM
# -----------------------------
def adicionar_item(id_categoria, nome, abreviacao, qtd_total, img_blob, id_usuario):
    con = conectar()
    cur = con.cursor()

    try:
        cur.execute("""
            INSERT INTO catalogo_itens
                (id_categoria, nome_item, abreviacao, quantidade_total,
                 quantidade_disponivel, imagem, id_usuario)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (id_categoria, nome, abreviacao, qtd_total,
              qtd_total, img_blob, id_usuario))
        con.commit()
        return True

    except Exception as e:
        print("Erro ao adicionar item:", e)
        return False

    finally:
        cur.close()
        con.close()


# -----------------------------
# 3) ATUALIZAR ITEM
# -----------------------------
def atualizar_item(id_item, nome, abreviacao, qtd_total, qtd_disp, img_blob, id_usuario):
    con = conectar()
    cur = con.cursor()

    try:
        cur.execute("""
            UPDATE catalogo_itens
            SET nome_item=%s, abreviacao=%s, quantidade_total=%s,
                quantidade_disponivel=%s, imagem=%s, id_usuario=%s
            WHERE id_item=%s
        """, (nome, abreviacao, qtd_total, qtd_disp,
              img_blob, id_usuario, id_item))
        con.commit()
        return True

    except Exception as e:
        print("Erro ao atualizar item:", e)
        return False

    finally:
        cur.close()
        con.close()


# -----------------------------
# 4) EXCLUIR ITEM
# -----------------------------
def excluir_item(id_item, id_usuario):
    con = conectar()
    cur = con.cursor()

    try:
        # só apaga item pertencente ao usuário
        cur.execute("""
            DELETE FROM catalogo_itens
            WHERE id_item = %s AND id_usuario = %s
        """, (id_item, id_usuario))

        con.commit()
        if cur.rowcount == 0:
            raise ValueError("Item não encontrado.")

    except Exception as e:
        cur.close()
        con.close()
        raise e

    finally:
        cur.close()
        con.close()

