
while (True):
    valorDivida = int(input("Digite o valor da dívida: "))

    for parcelas in range(1, 13):
        if parcelas == 1:
            juros = 0
        elif parcelas == 3:
            juros = 10
        elif parcelas == 6:
            juros = 15
        elif parcelas == 9:
            juros = 20
        elif parcelas == 12:
            juros = 25
        else:
            continue

        valorJuros = valorDivida * (juros / 100)
        valorTotal = valorDivida + valorJuros
        valorParcela = valorTotal / parcelas

        print(
            f"Total:R$ {valorTotal:.2f} Juros:R$ {valorJuros:.2f} Número de parcelas:{parcelas} Valor da Parcela:R$ {valorParcela:.2f}")



