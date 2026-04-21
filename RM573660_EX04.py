tipo = int(input("Escolha o tipo de investimento:\n1. CDB\n2. LCI\n3. LCA\nDigite (1, 2 ou 3): "))
valor = float(input("Digite o valor a ser resgatado: "))
dias = int(input("Digite o número de dias que o valor permaneceu investido: "))

if tipo not in [1, 2, 3]:
    print("Este tipo de investimento não foi apresentado na lista, selecione um válido!")
else:
    if tipo == 2 or tipo == 3:
        imposto = 0.0
    else:
        if dias <= 180:
            aliquota = 0.225
        elif dias <= 360:
            aliquota = 0.20
        elif dias <= 720:
            aliquota = 0.175
        else:
            aliquota = 0.15
        
        imposto = valor * aliquota

    print(f"O valor do imposto de renda a ser pago é: R$ {imposto:.2f}")