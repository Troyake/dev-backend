import requests

'''resposta =  requests.get('https://jsonplaceholder.typicode.com/users/3')

print("Status code: ", resposta.status_code)
print("\nCabeçalho: ", resposta.headers)
print("\nCorpo: ", resposta.text)
print("\nTipo de Conteudo: ", resposta.headers["Content-Type"])



resposta2 = resposta.json()
print("\nJSON: ", resposta2)

company_name = resposta2["company"]["name"]
print("\nNome da Empresa: ", company_name)'''

url = "https://httpbin.org/post"
dados = {"Usuario": "Otavio", "curso":"Backend Python"}

resposta = requests.post(url, json=dados)

print("Metodo: ", resposta.request.method)
print("Codigo: ", resposta.status_code)
print("Corpo da resposta: ", resposta.json())