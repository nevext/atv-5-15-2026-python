#introdução ao if else

name = input("Digite seu noem")
idade = int(input("Digite sua idade agr"))
if idade >= 18 and idade <= 59:
    print(f"Olá {name}, você é maior de idade, pode beber (tem quem vebe antes)")
if idade > 59:
    print(f"Olá {name}, idoso, melhor beber nn")
else: print(f"Olá {name}, dmenor")
