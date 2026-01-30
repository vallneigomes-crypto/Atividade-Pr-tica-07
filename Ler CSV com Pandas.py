import pandas as pd

print("Ler CSV com Pandas")
arquivo = input("Digite o nome do arquivo CSV: ")

try:
    dados = pd.read_csv(arquivo)

    media = dados["tempo_execucao"].mean()
    desvio = dados["tempo_execucao"].std()

    print("Média do tempo de execução:", round(media, 2))
    print("Desvio padrão:", round(desvio, 2))

except FileNotFoundError:
    print("Erro: arquivo não encontrado.")
except KeyError:
    print("Erro: coluna 'tempo_execucao' não existe.")
except:
    print("Erro ao ler o arquivo.")
