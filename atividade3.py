#utilisar variaceis e operadores

name = input("Nome por favor:")
n1 = int (input("Digite a sua nota da NPC 1: "))
n2 = int (input("Digite a sua nota da NPC 2: "))

media = (n1 + n2) / 2

print(f"Olá {name}, sua média é: {media}")
if media >= 8:
    print("passo")
    exit()

else: print("kk nem te conto")

print(" mas nao precisa s epreocupoar se, existe a nef\n")

print(""" [1] O que é a nef?
    [2] Como funciona a nef?
    [3] Quais são os benefícios da nef?
    [4] Quais são os riscos da nef?
    [5] Como se preparar para a nef?""")

choice = input(">")

match choice:
    case "1":
        print("A nef é a prova deps da prova, é normal na realidade n precisa s epreocuaor")
    case "2":
        print("nova oportunidade")
    case "3":
        print("beneficios: passar na prova deps")
    case "4":
        print("acho q nenhum")
    case "5":
        print("estuando com confianca ")
    case _:
        print("nem tem essa opcao")
        exit()