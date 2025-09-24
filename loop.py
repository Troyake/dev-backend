#Use um loop que leia números até que o usuário digite 0 e depois exiba a soma deles:

soma = 0

while True:
    num = float(input("Digite um número (0 para sair): "))
    if num == 0:
        break
    soma += num
print("A soma dos números é:", soma)