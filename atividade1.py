#praticar ebntrada e saida de dados

name = input("Digite seu nome bb:")
idade = int(input("Digite sua idade tmb:"))
curso = input("Digites oq tu estudas (curso):")

print(f"Olá {name}, bem vindo, confirme as informações: idade {idade} e curso {curso}\n")
confirm = int(input("Digite 1 para confirmar ou 2 para corrigir"))
if confirm == 1:
    print("Informações confirmadas, obrigado!")
    exit()
elif confirm == 2:
    print("vai ficar assim msm kkkkk tmj")
    exit()

