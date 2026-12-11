import math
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
    lados=[l1,l2,l3]

#verificação de tipo
    for lado in lados:
        if isinstance(lado, bool) or not isinstance(lado, (int, float)):
            raise TypeError('os valores devem ser números apenas');
    
#verificação de valor
    for lado in lados:
        if lado <= 0:
            raise ValueError('os lados não podem ser nulos ou negativos')

    return l1+l2 > l3 and l2+l3>l1 and l3+l1>l2

def ler(msgm):
    """
        faz a leitura dos dados e levanta a exceção exata
    """
    try:
        value = float(input(msgm).strip())
    except ValueError as exc:
        raise TypeError(f'não é um número!') from exc
    if not math.isfinite(value) or value <= 0:
        raise ValueError('os lados não podem ser nulos ou negativos')
    return value

def main():
    try:
        l1 = ler('insira o valor do primeiro lado: ')
        l2 = ler('insira o valor do segundo lado: ')
        l3 = ler('insira o valor do terceiro lado: ')
        resultado = verificar(l1, l2, l3)

    except ValueError as msg:
        print(f'ERRO DE VALOR: {msg}')
        return
    
    except TypeError as msg:
        print(f'ERRO DE TIPO: {msg}')
        return

    print(f'A afirmação de que este é um triângulo válido é: {resultado}')

if __name__ == "__main__" :
    main()
