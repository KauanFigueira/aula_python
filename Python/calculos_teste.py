

num1 = input("Escreva um número:")
num2 = input("Escreva outro número:")

soma    = int(num1)+int(num2)
divid   = int(num1)/int(num2)
mult    = int(num1)*int(num2)

print("Os resultados são:")
print(
    f"Soma ({num1}+{num2}): {soma}",
    f"\nDivisão ({num1}/{num2}): {divid}",
    f"\nMultiplicação ({num1}*{num2}): {mult}"
)