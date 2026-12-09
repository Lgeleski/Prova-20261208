import csv

alturas_m = []

with open("hw_25000.csv", mode="r", encoding="utf8") as arq:
    leitor = csv.reader(arq)
    next(leitor, None)

    for linha in leitor:
        if len(linha) >= 2:
            try:
                altura_pol = float(linha[1])
                altura_m = altura_pol * 0.0254
                alturas_m.append(altura_m)
            except ValueError:
                pass

menor = min(alturas_m)
maior = max(alturas_m)
media = sum(alturas_m) / len(alturas_m)

print(f"a. Menor altura é: {menor:.2f} m")
print(f"b. Maior altura é: {maior:.2f} m")
print(f"c. A media é: {media:.2f} m")