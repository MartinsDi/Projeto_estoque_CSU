import pyodbc

# Função para conectar ao banco SQL Server com autenticação do Windows
def conectar_banco():
    try:
        conexao = pyodbc.connect(
            'DRIVER={ODBC Driver 17 for SQL Server};'
            'SERVER=.\SQLEXPRESS;'
            'DATABASE=Teste;'
            'Trusted_Connection=yes;'
        )
        print("Conexão bem-sucedida com Windows Authentication!")
        return conexao
    except Exception as e:
        print(f"Erro na conexão: {e}")
        return None

# Função para pesquisar dados no banco
def pesquisar_dados(conexao, tabela):
    try:
        cursor = conexao.cursor()
        consulta = f"SELECT * FROM {tabela}"
        cursor.execute(consulta)
        resultados = cursor.fetchall()

        for linha in resultados:
            print(linha)
    except Exception as e:
        print(f"Erro na pesquisa: {e}")
    finally:
        cursor.close()

# --- Exemplo de uso ---
if __name__ == "__main__":
    conexao = conectar_banco()
    if conexao:
        pesquisar_dados(conexao, 'Clientes')
        conexao.close()