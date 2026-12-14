"""
Analisa uma frase introduzida pelo utilizador.

Calcula o número de caracteres, palavras e vogais,
apresentando também o tipo de dados de cada variável.
"""

VERMELHO = '\033[91m'
VERDE = '\033[92m'
AMARELO = '\033[93m'
AZUL = '\033[94m'
CYAN = '\033[96m'
RESET = '\033[0m'

VOGAIS = 'aeiouáéíóúàèìòùãõâêô'


def ler_frase(msg):
    """Solicita uma frase e impede a entrada de texto vazio."""
    while True:
        frase = input(msg)

        if not frase.strip():
            print(f'{VERMELHO}ERRO:{RESET} frase vazia!')
            print(f'{AMARELO}INSIRA UMA FRASE VÁLIDA!{RESET}')
            continue

        return frase


def contar_vogais(frase):
    """Conta as vogais presentes na frase usando a constante VOGAIS."""
    if len(VOGAIS) == 0:
        return 0

    vogais_minusculas = VOGAIS.lower()
    total = 0

    for letra in frase.lower():
        if letra in vogais_minusculas:
            total += 1

    return total


def analisar_frase(frase):
    """Calcula as estatísticas da frase."""
    return {
        'frase': frase,
        'count_chars': len(frase),
        'count_words': len(frase.split()),
        'count_vogals': contar_vogais(frase),
    }


def apresentar_resultados(dados):
    """Apresenta os resultados da análise da frase."""
    print(
        f'=============='
        f'\nA FRASE "{CYAN}{dados["frase"]}{RESET}" TEM:'
        f'\n=============='
        f'\n{VERDE}{dados["count_chars"]}{RESET} caracteres'
        f'\n{VERDE}{dados["count_words"]}{RESET} palavras'
        f'\n{VERDE}{dados["count_vogals"]}{RESET} vogais'
    )


def apresentar_tipos(dados):
    """Apresenta o tipo de dados de cada variável."""
    print(
        f'=============='
        f'\nA VARIÁVEL:'
        f'\n=============='
    )

    for nome, valor in dados.items():
        print(
            f'{AZUL}\'{nome}\'{RESET}'
            f' é do tipo: {AMARELO}{type(valor)}{RESET}'
        )

    print(
        f'{AZUL}\'VOGAIS\'{RESET}'
        f' é do tipo: {AMARELO}{type(VOGAIS)}{RESET}'
    )


def main():
    """Executa o programa principal."""
    frase = ler_frase('Insira a frase:\n')
    dados = analisar_frase(frase)

    apresentar_resultados(dados)
    apresentar_tipos(dados)


if __name__ == '__main__':
    main()