peso = float(input("Digite seu peso: "))
altura = float(input("Digite sua altura: "))

imc = peso / (altura * altura)

if imc < 18.5:
    print("Você está abaixo do peso.")
elif imc >= 18.5 and imc <= 24.9:
    print("Peso normal.")
elif imc >= 25.0:
    print("Sobrepeso.")
    
    