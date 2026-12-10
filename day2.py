def verificar(l1, l2, l3):
    """
    Esta funcao verifica se os lados do triangulo formam relamente um triangulo valido

    Args:
        l1: primeiro lado
        l2: segundo lado
        l3: terceiro lado
    
    return:
        retorna o booleano correspondente ao resultado da soma e comparação, isto é, True se os lados do triangulo sao validos, e False caso forem invalidos
    """
    return l1+l2 > l3 and l2+l3>l1 and l3+l1>l2


def main():
    try:
        l1 = float(input('insira o valor do primeiro lado: '))
        l2 = float(input('insira o valor do segundo lado: '))
        l3 = float(input('insira o valor do terceiro lado: '))
    except ValueError:
            print('INSIRA APENAS NÚMEROS DECIMAIS E INTEIROS VÁLIDOS!')
            return

    if (l1 < 1 or l2 < 1 or l3 < 1):
            print('ERRO: Todos os lados devem ser maiores que zero!')
            return

    resultado = verificar(l1, l2, l3)
    print(f'A afirmação de que este é um triângulo válido é:{resultado}')

if __name__ == "__main__" :
    main()
