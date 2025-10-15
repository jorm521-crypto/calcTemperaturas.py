# Recebe a quantidade inicial de produtos em estoque
estoque = int(input("Digite a quantidade inicial de produtos em estoque: "))

while True:
    entrada = input("Digite 'venda' para registrar uma venda, 'repor' para reposição ou 'sair' para finalizar: ").strip().lower()
   
    if entrada == "sair":
        break
    elif entrada == "venda":
        quantidade_venda = int(input("Digite a quantidade vendida: "))
        if quantidade_venda <= estoque:
            estoque -= quantidade_venda
        else:
            print("Venda não pode ser registrada. Estoque insuficiente.")
    elif entrada == "repor":
        quantidade_repor = int(input("Digite a quantidade a repor: "))
        estoque += quantidade_repor
    else:
        print("Comando inválido. Tente novamente.")

print(f"Saldo final de produtos em estoque: {estoque}")
