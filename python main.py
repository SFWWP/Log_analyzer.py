import os


def analisar_log(caminho_arquivo):
    erros = []

    try:
        with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
            for linha in arquivo:
                linha_lower = linha.lower()
                # Agora pega maiúsculas e minúsculas sem erro (Ex: ERROR, Error, error)
                if "error" in linha_lower or "failed" in linha_lower or "exception" in linha_lower:
                    erros.append(linha.strip())

    except FileNotFoundError:
        print(f"Erro: O arquivo '{caminho_arquivo}' não foi encontrado.")
        return
    except Exception as e:
        print(f"Ocorreu um erro ao ler o arquivo: {e}")
        return

    # Exibe o resultado
    if erros:
        print("Erros encontrados no log:")
        for erro in erros:
            print(erro)
    else:
        print("Nenhum erro encontrado no log.")


if __name__ == "__main__":
    analisar_log('servidor.log')
