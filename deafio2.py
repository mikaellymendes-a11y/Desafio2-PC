# Entrada de dados
alunos = int(input("Quantidade de alunos: "))
monitores = int(input("Quantidade de monitores: "))
convidados = int(input("Quantidade de convidados: "))

# Cálculo do total
total = alunos + monitores + convidados

# Verificações
if convidados > 20:
    print("Erro: número de convidados excede o limite de 20.")
elif total > 100:
    print("Erro: número total de pessoas excede a quantidade de ingressos (100).")
else:
    print("Tudo certo! O evento pode ser realizado.")
    print(f"Total de pessoas: {total}")