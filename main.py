import requests

def obterDadosCep(cep):
    url = f"https://viacep.com.br/ws/{cep}/json/"
    response = requests.get(url)
    if response.status_code == 200:
        dados = response.json()
        print("sucess")
        return dados
    else:
        return None

