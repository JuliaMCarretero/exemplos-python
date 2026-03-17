import os
os.system ("cls")
valor01 = float(input("digite quantas horas por dia você estuda:"))

if(valor01<=2):
    print ("pouco estudo")

elif(valor01>=2 and valor01 <=4):
    print("Estudo médio")

else:
    print("Muito estudo")