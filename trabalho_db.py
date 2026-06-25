import os
import psycopg2
from psycopg2 import OperationalError
from dotenv import load_dotenv

# Carrega as variáveis contidas no arquivo .env
load_dotenv()

# Configuração do banco puxando do ambiente (com valores padrão caso não encontre)
DB_CONFIG = {
    "host":     os.getenv("DB_HOST", "localhost"),
    "port":     int(os.getenv("DB_PORT", 5432)),
    "dbname":   os.getenv("DB_NAME", "mercadinho"),
    "user":     os.getenv("DB_USER", "postgres"),
    "password": os.getenv("DB_PASSWORD", "postgres"),
}

def conectar():
    try:
        return psycopg2.connect(**DB_CONFIG)
    except OperationalError as e:
        print(f"[ERRO] {e}")
        return None

CONSULTA_1_SQL = '''
SELECT p.nome, SUM(iv.quantidade) AS total_unidades_vendidas,
       SUM(iv.quantidade * iv.precounitario) AS receita_total
FROM itemvenda iv
JOIN produto p ON p.idproduto = iv.idproduto
GROUP BY p.idproduto, p.nome
ORDER BY total_unidades_vendidas DESC LIMIT 5;
'''

CONSULTA_2_SQL = '''
SELECT p.nome, ml.percentual_meta, p.preco,
       MAX(ic.precocompra) AS preco_ultima_compra,
       ROUND(MAX(ic.precocompra)*(1+ml.percentual_meta/100.0),2) AS preco_esperado,
       ROUND(p.preco-MAX(ic.precocompra)*(1+ml.percentual_meta/100.0),2) AS resultado
FROM metalucro ml
JOIN produto p ON p.idproduto = ml.idproduto
JOIN itemcompra ic ON ic.idproduto = p.idproduto
GROUP BY p.idproduto, p.nome, p.preco, ml.percentual_meta
ORDER BY resultado ASC;
'''

def executar_consulta(conn, sql, headers):
    with conn.cursor() as cur:
        cur.execute(sql)
        rows = cur.fetchall()
    print('\n' + ' | '.join(headers))
    print('-' * 70)
    for row in rows:
        print(' | '.join(str(v) for v in row))

def menu():
    print("\n[1] Top 5 Produtos Mais Vendidos")
    print("[2] Verificação de Preço vs Meta de Lucro")
    print("[0] Sair")
    return input("Opção: ").strip()

def main():
    conn = conectar()
    if not conn: return
    try:
        while True:
            op = menu()
            if op == "1":
                executar_consulta(conn, CONSULTA_1_SQL, ["Produto","Unidades","Receita"])
            elif op == "2":
                executar_consulta(conn, CONSULTA_2_SQL, ["Produto","Meta%","Preço","Últ.Compra","Esperado","Result"])
            elif op == "0": break
    finally:
        conn.close()

if __name__ == "__main__":
    main()