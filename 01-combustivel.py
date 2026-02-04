import os 

#Limpando a Tela
os.system("cls")
 
#1 Passo - Entrada de Dados 
print("Exemplo 01 - Combustivel")

km = float(input("Digite os KM percorridos: ")) 
litros = float(input("Digite os Litros gastos: "))

#2 Passo - Processamento de Dados
consumo = km / litros

#3 Passo - Saida 
print("Consumo:", consumo, "km/l")