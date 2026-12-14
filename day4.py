
import random
import os

VERMELHO = '\033[91m'
VERDE = '\033[92m'
AMARELO = '\033[93m'
AZUL = '\033[94m'
ROXO = '\033[95m'
CIANO = '\033[96m'
BRANCO = '\033[97m'
RESET = '\033[0m'


def limpar():
    os.system('cls' if os.name == 'nt' else 'clear')


def ler(msg):
    """
    Lê a entrada e trata possíveis exceções.
    """
    try:
        valor = int(input(f'{msg}\n'))

    except ValueError:
        raise ValueError('É esperado apenas números inteiros!')

    if valor < 1 or valor > 100:
        raise ValueError('Os números devem estar entre 1 e 100!')

    return valor


def main():
    limpar()

    lucky = random.randint(1, 100)
    tries = 3
    pts = 100

    print(f'{CIANO}=== JOGO DA ADIVINHAÇÃO ==={RESET}')
    print(f'{AMARELO}Tente adivinhar um número entre 1 e 100!{RESET}')

    for trie in range(1, tries + 1):
        while True:
            try:
                valor = ler('Tente adivinhar o número correto')

            except ValueError as exc:
                print(f'{VERMELHO}ERRO: {exc}{RESET}')
                continue
            break

        if lucky == valor:
            print(
                f'{VERDE}Parabéns! Acertaste corretamente!'
                f'\n{AZUL}O número sortudo é {VERDE}{lucky}{RESET}'
            )

            print(f'{AMARELO}Acertaste na tentativa {trie}!{RESET}')
            break

        else:
            pts -= 100 / tries
            if pts < 0:
                pts *= -1

            if lucky > valor:
                print(f'{VERMELHO}FALHASTE! {AZUL}O número é maior!{RESET}')

            else:
                print(f'{VERMELHO}FALHASTE! {AZUL}O número é menor!{RESET}')
            if tries-trie != 0:
                print(
                    f'{AMARELO}Restam apenas '
                    f'{VERMELHO}{tries - trie} '
                    f'{AMARELO}tentativas.{RESET}'
                )

    else:
        print(f'{VERMELHO}GAME OVER!{RESET}')
        print(f'{AZUL}O número sortudo era: {lucky}{RESET}')

    print(f'{CIANO}Pontuação final: {pts:.0f}{RESET}')


if __name__ == "__main__":
    main()
