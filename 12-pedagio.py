import os 

os.system

tipo = int(input("1-Carro 2-Moto 3-Caminhão: "))

if tipo == 1:
    print("Valor: R$10,00")
elif tipo == 2:
    print("Valor: R$5,00")
elif tipo == 3:
    print("Valor: R$20,OO")
else: 
    print("Tipo Inválido")