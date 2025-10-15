def caixa_eletronico(valor_saque):
    c100 = c50 = c20 = c10 = 0
    saldo = valor_saque

    while saldo >= 100:
        c100 += 1
        saldo -= 100
    while saldo >= 50:
        c50 += 1
        saldo -= 50
    while saldo >= 20:
        c20 += 1
        saldo -= 20
    while saldo >= 10:
        c10 += 1
        saldo -= 10

    resultado = []
    if c100 > 0:
        resultado.append(f"{c100} nota{'s' if c100 > 1 else ''} de 100")
    if c50 > 0:
        resultado.append(f"{c50} nota{'s' if c50 > 1 else ''} de 50")
    if c20 > 0:
        resultado.append(f"{c20} nota{'s' if c20 > 1 else ''} de 20")
    if c10 > 0:
        resultado.append(f"{c10} nota{'s' if c10 > 1 else ''} de 10")

    return ", ".join(resultado)

# Uso exemplo
print(caixa_eletronico(380))
