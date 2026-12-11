import math

def classify(result):
    if result < 18.5 :
        return('Abaixo do Peso')
    elif result < 25.0 :
        return('Peso normal')
    elif result < 30.0 :
        return('Sobrepeso')
    elif result < 35.0 :
        return('Obesidade I')
    elif result < 40.0 :
        return('Obesidade II')
    else :
        return('Obesidade III')

def imc(p, h):
    return p / (h * h)

def lerP(msg):
    try:
        value = float(input(msg))
    except ValueError:
        raise TypeError(f'não existem pesos representados por valores diferentes de números')
    if not math.isfinite(value) or value <= 0 :
        raise ValueError(f'não existem pesos nulos ou negativos')
    return value

def lerH(msg):
    try:
        value = float(input(msg))
    except ValueError:
        raise TypeError(f'não existem alturas representados por valores diferentes de números')
    if not math.isfinite(value) or value < 1.50 :
        raise ValueError(f'para este programa escolhemos apenas considerar apartir da altura de 1,50m')
    return value

def main():
    try:
        peso = lerP('quanto pesas?\n')
        altura = lerH('quanto tens de altura?\n')
    
    except ValueError as exc:
        print(f'ERROR DE VALOR: {exc}')
        return

    except TypeError as exc:
        print(f'ERRO DE TIPO: {exc}')
        return
    fronteiras = [
    18.49, 18.5,
    24.99, 25.0,
    29.99, 30.0,
    34.99, 35.0,
    39.99, 40.0,
    ]
    print(classify(imc(peso, altura)))
    print(f'TESTE COM 10 FRONTEIRAS')
    for valor in fronteiras :
        print(classify(valor))

if __name__=='__main__' :
    main()