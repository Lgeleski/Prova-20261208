print("Algoritmo para calcular o valor final de compra ")
print()

valor = float(input("Valor da compra: "))
pagamento = (input("Informe o metodo de compra utilizado, dinheiro ou pix,a vista, 3x, 4x: ")).lower()

if pagamento == "dinheiro" or pagamento =="pix":
    final = valor * 0.90
elif pagamento == "a vista":
    final = valor * 0.95
elif pagamento == "3x":
    final = valor
elif pagamento == "4x":
    final = valor * 1.15
else:
    print("Forma de pagamento inválida")
    final = valor    
    
print(f"O valor final da compra é {final:.2f}R$")