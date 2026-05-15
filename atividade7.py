#mini sistema de login legaal introdução a comparação de dados

import time #hehe

username = "lab123"
password = "lab123"

texto = """Ola bem vindo
vamos começar com as atividades."""

for letra in texto:
    print(letra, end="", flush=True)  #tinha esquecido do flush e tmb asntes eram todos dentro de uma aspas tripla agora dividi em 3 pra ficar mais dinamico
    time.sleep(0.10)

time.sleep(1.00)
texto2 = """\n...
...
"""
for letra in texto2:
    print(letra, end="", flush=True)
    time.sleep(0.10)

time.sleep(1.00)

texto3 = """\nserviço descontecado faça login novamente 
....."""

for letra in texto3:
    print(letra, end="", flush=True)
    time.sleep(0.10)

time.sleep(1.00)

username = input("\nusername:")  #aqui tinha errado pq coloquei so input e tava ettentando entender pq o user passacva direto
password = input("password:")

if username == "lab123" and password == "lab123":
    print("Login bem sucedido, pode acessar as atividades")

    print("""\n [1] anotações sobre uso de python
                [2] anotações sobre operadores aritméticos
                [3] anotaç~oes de relacionais e modulos
                [4] anotacoes de introdução ao if else
                [5] ver conversor de temperatura""")

    choice = input(">")

    match choice:
        case "1":
            print("anotações sobre uso de python: \n - Python é uma linguagem de programação de alto nível, fácil de aprender e usar. \n - É amplamente utilizada para desenvolvimento web, análise de dados, inteligência artificial, automação e muito mais. \n - Python possui uma sintaxe clara e legível, o que facilita a escrita e a manutenção do código.")
        case "2":
            print("anotações sobre operadores aritméticos: \n - Os operadores aritméticos são usados para realizar operações matemáticas. \n - Os principais operadores aritméticos incluem: + (adição), - (subtração), * (multiplicação), / (divisão) e % (módulo). \n - O operador de módulo retorna o resto da divisão entre dois números.")
        case "3":
            print("anotações sobre operadores relacionais e módulos: \n - Os operadores relacionais são usados para comparar valores. \n - Os principais operadores relacionais incluem: == (igual), != (diferente), > (maior), < (menor), >= (maior ou igual), <= (menor ou igual). \n - O operador de módulo % retorna o resto da divisão entre dois números.")
        case "4":
            print("anotações de introdução ao if else: \n - A estrutura if else é usada para tomar decisões no código. \n - A sintaxe básica é: if condição: bloco de código elif outra_condição: bloco de código else: bloco de código. \n - O bloco de código dentro do if é executado se a condição for verdadeira, caso contrário, o bloco de código dentro do else é executado.")
        case "5":
            print("ver conversor de temperatura: \n - O conversor de temperatura é uma ferramenta que permite converter temperaturas entre diferentes unidades, como Celsius, Fahrenheit e Kelvin. \n - A fórmula para converter Celsius para Fahrenheit é: F = (C * 9/5) + 32. \n - A fórmula para converter Fahrenheit para Celsius é: C = (F - 32) * 5/9.")
        case _:
            print("bixo tu escreveu errado ou o que? nem tem essa opcao")
            exit()

else:
    print("Login falhou, tente novamente (rodando o programa de novo pra tentar)")
    exit()