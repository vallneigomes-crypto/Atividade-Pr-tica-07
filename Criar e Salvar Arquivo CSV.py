import csv

print("Criar e Salvar Arquivo CSV")
arquivo = input("Digite o nome do arquivo CSV para salvar: ")

pessoas = [
    ["Nome", "Idade", "Cidade"],
    ["Ana", 25, "São Paulo"],
    ["Carlos", 30, "Rio de Janeiro"],
    ["Mariana", 22, "Belo Horizonte"]
]

try:
    with open(arquivo, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(pessoas)

    print("Arquivo CSV salvo com sucesso.")

except:
    print("Falha ao salvar o arquivo CSV.")
