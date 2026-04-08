
while (True):
    precoCarro = int(input("Digite o preço do carro: "))
    precoaVista  =  precoCarro * 0.80
    print("O preço final á vista com desconto 20% é", precoaVista)
    for numeroparcelas in range(6, 61, 6):
        juros = (numeroparcelas / 6) * 0.03
        precoFinal = precoCarro * (1 + juros)
        precoParcelas = precoFinal / numeroparcelas

        print( f"O preço final parcelado em {numeroparcelas}x é de R${precoFinal:.2f} com parcelas de R${precoParcelas:.2f}")


