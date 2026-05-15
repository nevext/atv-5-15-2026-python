#trabalhar operadores arimeticos matematicos ((nnn gosto de matematica))

n1 = int(input("Digite um numero inteiro:"))
n2 = int(input("Digite outro numero inteiro:"))

suma = n1 + n2
subt = n1 - n2
multi = n1 * n2
divi = n1 / n2
rest = n1 % n2 #resto da divisão

print(f"A soma de {n1} e {n2} é: {suma}")
print(f"A subtração de {n1} e {n2} é: {subt}")
print(f"A multiplicação de {n1} e {n2} é: {multi}")
print(f"A divisão de {n1} e {n2} é: {divi}")
print(f"O resto da divisão de {n1} por {n2} é: {rest}")

resp = input("Deseja realizar outra operação? (s/n): ")
if resp.lower() == 's':
    print("Reinicie o programa para realizar outra operação kk")
else:    print("tks a loot")