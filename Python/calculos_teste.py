import math

num1 = int(input("Escreva um número:"))
num2 = int(input("Escreva outro número:"))

if num1%2 == 0:
    print(f"O número {num1} é par")
else:
    print(f"O número {num1} é impar")

if num2%2 == 0:
    print(f"O número {num2} é par")
else:
    print(f"O número {num2} é impar")

soma    = num1+num2
divid   = num1/num2
mult    = num1*num2

print("Os resultados são:")
print(
    f"Soma ({num1}+{num2}): {soma}",
    f"\nDivisão ({num1}/{num2}): {divid}",
    f"\nMultiplicação ({num1}*{num2}): {mult}"
)


a = input("escreva o número de a:")
b = input("escreva o número de b:")
c = input("escreva o número de c:")

a = int(a)
b = int(b)
c = int(c)

def bhaskara(a, b, c):
    delta = (b ** 2) - (4 * a * c)
    
    if a == 0:
        return "O coeficiente 'a' deve ser diferente de zero."
    elif delta < 0:
        return "A equação não possui raízes reais (delta negativo)."
    else:
        x1 = (-b + math.sqrt(delta)) / (2 * a)
        x2 = (-b - math.sqrt(delta)) / (2 * a)
        return x1, x2

resultado_bhaskara = bhaskara(a,b,c)
print("\nEste é o resultado aproximado de bhaskara:")
print(resultado_bhaskara)
print("\nEste é o resultado arredondado de bhaskara:")
print(round(resultado_bhaskara[0],2),
      f",{round(resultado_bhaskara[1],2)}"
      )



