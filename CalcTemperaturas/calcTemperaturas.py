# Lista para armazenar as temperaturas da semana
temperaturas = []

# Entrada das temperaturas dos 7 dias:

for i in range(7):
    temp = float(input(f"Digite a temperatura do dia {i+1}: "))
    temperaturas.append(temp)

# Cálculo da média da semana:

media = sum(temperaturas) / 7

# Encontrar a maior e a menor temperatura:

maior_temp = max(temperaturas)
menor_temp = min(temperaturas)

# Exibir os resultados:

print(f"Média da semana: {media:.2f}")

print(f"Maior temperatura{maior_temp:.2f}")

print(f"Menor temperat {menor_temp:.2f}")
