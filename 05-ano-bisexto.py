import os 

os.system

ano = int(input("Digite o ano: "))

if ano % 4 == 0:
    print("Ano Bissexto")
else:
    print("Não é bissexto")