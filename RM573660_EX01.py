colaboradores = int(input("informe o número de colaboradores: "))

votoNaseg = 0
votoNater = 0
votoNaqua = 0
votoNaqui = 0
votoNasex = 0

for i in range(colaboradores):


    diasDaSemana =  'SEG-segunda-feira, TER-terça-feira, QUA-quarta-feira, QUI-quinta-feira, SEXT-sexta-feira'
    print("Digite a abreviação dos dias da Semana", diasDaSemana)
    diaPreferencia = input("Informe o dia de sua preferência: ")
    if diaPreferencia.upper() == 'SEG':
        votoNaseg+=1
    elif   diaPreferencia.upper() == 'TER':
        votoNater +=1
    elif diaPreferencia.upper() == 'QUA':
        votoNaqua +=1
    elif diaPreferencia.upper() == 'QUI':
        votoNaqui+=1
    elif diaPreferencia.upper() == 'SEX':
        votoNasex+=1
    else:
        print("opção inválida")

maiorVoto = votoNaseg

if votoNater > maiorVoto:
    maiorVoto = votoNater
elif votoNaqua > maiorVoto:
    maiorVoto = votoNaqua
elif  votoNaqui > maiorVoto:
    maiorVoto = votoNaqui
elif  votoNasex > maiorVoto:
    maiorVoto = votoNasex

diasVencedores = ""
contagemVencedores = 0

if votoNaseg == maiorVoto:
    diasVencedores += "Segunda-feira "
    contagemVencedores += 1
if votoNater == maiorVoto:
    diasVencedores += "Terça-feira "
    contagemVencedores += 1
if votoNaqua == maiorVoto:
    diasVencedores += "Quarta-feira "
    contagemVencedores += 1
if votoNaqui == maiorVoto:
    diasVencedores += "Quinta-feira "
    contagemVencedores += 1
if votoNasex == maiorVoto:
    diasVencedores += "Sexta-feira "
    contagemVencedores += 1

if contagemVencedores > 1:
    print("Houve um empate entre os dias:", diasVencedores)
    print("Quantidade de votos de cada um:", maiorVoto)
else:
    print("O dia escolhido pelos colaboradores é:", diasVencedores)
    print("Total de votos:", maiorVoto)












