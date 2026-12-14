VERMELHO = '\033[91m'
VERDE = '\033[92m'
AMARELO = '\033[93m'
AZUL = '\033[94m'
ROXO = '\033[95m'
CYAN = '\033[96m'
BRANCO = '\033[97m'
RESET = '\033[0m'

def lerfrase(msg):
    while True:
        frase = input(msg)
        if not frase.strip():
            print(f'{VERMELHO}ERRO:{RESET} frase vazia!')
            print(f'{AMARELO}INSIRA UMA FRASE VÁLIDA!{RESET}')
            continue
        return frase

def main():
    frase=lerfrase('insira a frase:\n')
    count_chars = len(frase)
    count_words = len(frase.split())
    count_vogals = 0
    vogals = 'aeiouáéíóúàèìòùãõâêô'
    for letra in frase.lower() :
        if letra in vogals :
            count_vogals += 1
    print(
        f'=============='
        f'\nA FRASE \"{CYAN}{frase}{RESET}\" TEM:'
        f'\n=============='
        f'\n{VERDE}{count_chars}{RESET} caracteres'
        f'\n{VERDE}{count_words}{RESET} palavras'
        f'\n{VERDE}{count_vogals}{RESET} vogais'
    )
    print(
        f'=============='
        f'\nA VARIÁVEL:'
        f'\n=============='
        f'\n{AZUL} \'frase\'{RESET} é do tipo:{AMARELO} {type(frase)}{RESET}'
        f'\n{AZUL} \'vogals\'{RESET} é do tipo:{AMARELO} {type(vogals)}{RESET}'
        f'\n{AZUL} \'letra\'{RESET} é do tipo:{AMARELO} {type(letra)}{RESET}'
        f'\n{AZUL} \'count_words\'{RESET} é do tipo:{AMARELO} {type(count_words)}{RESET}'
        f'\n{AZUL} \'count_chars\'{RESET} é do tipo:{AMARELO} {type(count_chars)}{RESET}'
        f'\n{AZUL} \'count_vogals\'{RESET} é do tipo:{AMARELO} {type(count_vogals)}{RESET}'
    )

if __name__ == '__main__' :
    main()