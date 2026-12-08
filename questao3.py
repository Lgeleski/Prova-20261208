numeros = []

print("Programa que solicta 12 números e armazena em lista")
print()

for i in range (12):
    n = float(input(f"Informe o {i+1} número: "))
    numeros.append(n)

numeros.sort()
meio = numeros[1:11]

print(f"Valores do meio (ordem crescente) ")
for t in meio:
    print(t)