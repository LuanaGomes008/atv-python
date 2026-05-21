int = int(input("Digite um número de 1 a 12: "))

if int == 1:
    int = "janeiro"
elif int == 2:
    int = "fevereiro"
elif int == 3:
    int = "março"
elif int == 4:
    int = "abril"
elif int == 5:
    int = "maio"
elif int == 6:
    int = "junho"
elif int == 7:
    int = "julho"
elif int == 8:
    int = "agosto"
elif int == 9:
    int = "setembro"
elif int == 10:
    int = "outubro"
elif int == 11:
    int = "novembro"
elif int == 12:
    int = "dezembro"
elif int < 1 or int > 12:
    print("Mês do ano inválido")
    
print(int)
    
    