#Calcular soma 15+27
a = 15
b = 27
soma = a + b
print("O resultado da soma é:", soma);

#Multiplicar 12 por 8
c = 12
d = 8
resultado1 = c * d
print("O resultado da multiplicação é:", resultado1);

#Divida 25 por 4
e = 25
f = 4
resultado2 = e / f 
print("O resultado da divisão é:", resultado2);

#Descubra o resto da divisao de 37 por 5
g = 37
h = 5
resto = g % h
print("O resto é:", resto);

#Eleve 3 a potencia de 4
i = 3
j = 4
resultado4 = i ** j
print("O resultado é:", resultado4);

#Verifique se 10 é maior que 7
print(10>7);

#Verifique se 15 é igual a 20
print(15==20);

#Teste se 100 é menor ou igual a 100
print(100<=100);

#Veja se 45 é diferente de 30
print(45!=30);

#Verifiques se 5 > 2 e 8 > 3
print(5 > 2 and 8 > 3); 

#Verifique se 10 < 3 ou 4 == 4
print(10 < 3 or 4 == 4);

#Inverta o resultado logico de (7 > 2) 
print(not 7 > 2);

#Operadores de atrbuição
x = 10
x += 5
print(x)
x *= 2
print(x)
x -= 4
print(x)

#Operadores de identidade
#Verifique se a is b e depois a is c
a = [1,2,3]
b = a
print(a is b)
c = [1,2,3]
print(a is c)
print(f"{a is b} e {a is c}")

#Operadores de associação

a = [1,2,3,4,5]
print(3 in a)

b = "casa"
c = "z"
print(c in b)
#ou
print('z' in 'casa')

#multiplo print

b = "casa"
c = "z"

if (c in b):
    print("Sim")
else: print ("Não")

print(f"3 está dentro de 1,2,3,4?: {3 in a}. E z está na palavra casa?: {c in b}")