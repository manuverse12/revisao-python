import os 

os.system("cls")

cor = input("Digite a cor do semáfaro: ")

if cor == "verde":
    print("Posso Passar")
elif cor == "amarelo":
    print("Atenção")
elif cor == "vermelho":
    print("Pare")
else:
    print("Cor Inválida")
