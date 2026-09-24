contador = 0
num = int(input("Digite um número: "))

for cont in range(1, num+1):
    print(cont, end=" ")
    if num%cont == 0:
        contador += 1
print(f"\nO número {num} foi divisível {contador} vezes")
if contador>2:
    print("E por isso ele não é um número primo.")
else:
    print("E por isso ele é um número primo.")