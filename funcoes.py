# Calculadora IMC


def calcula_imc(peso, altura):
    imc = peso/(altura**2)
    return imc



def classificar_imc(imc):
    if imc < 18.5:
        print("Seu imc é:", imc, "- você está abaixo do peso")
    elif imc >= 18.5 and imc <= 24.9:
        print("Seu imc é:", imc, "- você está no peso normal")
    elif imc > 24.9 and imc <= 29.9:
        print("Seu imc é:", imc, "- você está com sobrepeso")
    elif imc > 29.9 and imc <= 39.9:
        print("Seu imc é:", imc, "- você está obeso")
    else: 
        print("Seu imc é:", imc, "- você está com obesidade grave")



def main():
    peso = float(input("Qual seu peso em kilos?: "))
    altura = float(input("Qual sua altura em metros?: "))
    imc = calcula_imc(peso, altura)
    classificar_imc(imc)
    
main()
    

