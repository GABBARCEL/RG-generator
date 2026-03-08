# Como não existe algoritmo nacional padrozinado, os estados e seus orgãos emissores ficam encarregados por gerar os RGs. Por isso, esse programa gera na verdade, sequência aleatórias de números com formatação do RG de cada estado. Para os estados que o RG possuí o digito vereficador, estarei usando um algoritmo para cria-lo, garantindo que se torne plausível.
from secrets import choice

def sequencialSimples(estado=None):
    if estado == None:
        raise TypeError("O parâmetro estado deve ser preenchido para o RG ser formado. Para visualizar quais opções de estado a função suporta, use 'HELP' como parâmetro.")
    elif estado.upper() == "HELP":
        return"""
Você usou o comando de ajuda. Essa função retorna um RG já formatado para o estado posto como parâmetro na função, para usar o estado como parâmetro, deve-se colocalo entre aspas. ex: sequencialSimples('RS')

    Segue os estados compatíveis com ESTE comando.

        1. AP
        2. BA
        3. DF
        4. ES
        5. GO
        6. MA
        7. MS
        8. MT
        9. PA
        10. PR
        11. PB
        12. PE
        13. PI
        14. RN
        15. RS
        16. RO
        17. RR
        18. SC
        19. SE
        20. TO


[IMPORTANTE!] Para ter acesso a RGs de outros estados, use o parâmetro 'HELP' na função sequencialComDV ou minasGerais.
"""
    qntCaracteres = {'AP': 7,'BA': 8,'DF': 7,'ES': 8,'GO': 7,'MA': 8,'MS': 8,'MT': 9,'PA': 7,'PB': 7,'PE' : 7, 'PI': 8,'RN': 7,'RS': 10,'RO': 7,'RR': 7, 'SC' : 7,'SE': 8,'TO': 7}

    def genRG():
        RGlocal = []
        for i in range(1, (qntCaracteres[estado] + 1)):
            randomCrt = choice(range(0, 10))
            RGlocal.append(randomCrt)
        return RGlocal

    def formatacaoIndividual(RG):
        if estado == "PE" or estado == "SC":
            RG.insert(1, ".")
            RG.insert(5, ".")
            return RG
        else:
            return RG

    RG = genRG()
    RG = formatacaoIndividual(RG)
    RGformatado = "".join(map(str, RG))


    return RGformatado

def minasGerais(ajuda=None):
    if ajuda.upper() == "HELP":
        return"""
Você usou o comando de ajuda. Essa função retorna um RG com formatação do estado de Minas Gerais, e somente este estado. Para utiliza-lo, basta declara-lo sem parâmetro algum. ex: minasGerais()

[IMPORTANTE!] Para ter acesso a RGs de outros estados, use o parâmetro 'HELP' na função sequencialComDV ou sequenciaSimples.
"""


    def formatar(RG):
        RG.insert(3, ".")
        RG.insert(7, ".")
        return RG

    RGprimitivo = ["MG-"]
    for i in range(8):
        rndCaracter = choice(range(0,10))
        RGprimitivo.append(rndCaracter)

    RG = formatar(RGprimitivo)
    RG = "".join(map(str, RG))

    return RG

def sequencialComDV(estado=None):
    if estado == None:
        raise TypeError("O parâmetro estado deve ser preenchido para o RG ser formado. Para visualizar quais opções de estado a função suporta, use 'HELP' como parâmetro.")
    elif estado.upper() == "HELP":
        return"""
Você usou o comando de ajuda. Essa função retorna um RG já formatado para o estado posto como parâmetro na função, para usar o estado como parâmetro, deve-se colocalo entre aspas. ex: sequencialComDv('SP')

    Segue os estados compatíveis com ESTE comando.

        1. AC
        2. AL
        3. AM
        4. CE
        5. PR
        6. RJ
        7. SP


[IMPORTANTE!] Para ter acesso a RGs de outros estados, use o parâmetro 'HELP' na função sequencialSimples ou minasGerais.
"""

    qntCaracteres = {
        'AC': 7,
        'AL': 8,
        'AM': 8,
        'CE': 8,
        'PR': 7,
        'RJ': 8,
        'SP': 8
    }

    def genRgSemDV():
        RGprimitivo = []
        for i in range(1, (qntCaracteres[estado] + 1)):
            rndCaracter = choice(range(0,10))
            RGprimitivo.append(rndCaracter)
        return RGprimitivo

    def gerarDv(RGsemDv):
        soma = sum(RGsemDv)
        return (soma % 10)

    def formatar(RGlocal):
        if estado == "AC":
            RGlocal.insert(7, "-")
        elif estado == "AL" or estado == "AM" or estado == "CE":
            RGlocal.insert(8, "-")
        elif estado == "PR":
            RGlocal.insert(1, ".")
            RGlocal.insert(5, ".")
            RGlocal.insert(9, "-")
        elif estado == "RJ":
            RGlocal.insert(2, ".")
            RGlocal.insert(6, ".")
            RGlocal.insert(10, "-")
        elif estado == "SP":
            RGlocal.insert(2, ".")
            RGlocal.insert(6, ".")
            RGlocal.insert(10, "-")
        else:
            return RGlocal
    RG = genRgSemDV()
    DV = gerarDv(RG)
    RG.append(DV)
    formatar(RG)
    RG = "".join(map(str, RG))

    return RG