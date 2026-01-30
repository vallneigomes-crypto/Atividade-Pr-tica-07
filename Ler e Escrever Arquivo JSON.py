import json

arquivo = input("Digite o nome do arquivo JSON: ")

dados = {
    "nome": "João",
    "idade": 28,
    "cidade": "Curitiba"
}

try:
    with open(arquivo, "w", encoding="utf-8") as file:
        json.dump(dados, file, indent=4, ensure_ascii=False)

    with open(arquivo, "r", encoding="utf-8") as file:
        dados_lidos = json.load(file)

    print("Dados lidos do arquivo JSON:")
    print(dados_lidos)

except:
    print("Falha ao salvar ou ler o arquivo JSON.")
