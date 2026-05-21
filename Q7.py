salario = float(input("Digite seu salário atual: "))
tempoTrabalho = int(input("Digite seu tempo de contribuição (em anos): "))

if tempoTrabalho < 2:
    reajuste = 0.05
elif tempoTrabalho >= 2 and tempoTrabalho <= 5:
    reajuste = 0.1
elif tempoTrabalho > 5:
    reajuste =  0.15
    
aumento = salario * reajuste
novoSalario = salario + aumento
    
print(f"Seu salário com aumento: R$ {novoSalario:.2f}")
