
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


def ler(msg, minimo, maximo):
    """
    Lê a entrada e trata possíveis exceções.
    """
    while True:
        try:
            valor = int(input(f'{msg}\n'))
            if valor < minimo or valor > maximo:
                raise ValueError(f'Os números devem estar entre {minimo} e {maximo}!')
            return valor
        except ValueError as exc:
            print(f'{VERMELHO}ERRO:{RESET}{exc}')

def main(tries=3, pts=100, minimo=1, maximo=100):
    
    if tries <= 0:
        raise ValueError('O número de tentativas deve ser positivo!')

    if pts < 0:
        raise ValueError('A pontuação inicial não pode ser negativa!')

    if minimo >= maximo:
        raise ValueError('O mínimo deve ser menor que o máximo!')

    limpar()
    pontuacao_inicial = pts
    lucky = random.randint(minimo, maximo)


    print(f'{CIANO}=== JOGO DA ADIVINHAÇÃO ==={RESET}')
    print(f'{AMARELO}Tente adivinhar um número entre {minimo} e {maximo}!{RESET}')

    for attempt in range(1, tries + 1):
        valor = ler('Tente adivinhar o número correto', minimo, maximo)
        if lucky == valor:
            print(
                f'{VERDE}Parabéns! Acertaste corretamente!'
                f'\n{AZUL}O número sortudo é {VERDE}{lucky}{RESET}'
            )

            print(f'{AMARELO}Acertaste na tentativa {attempt}!{RESET}')
            break

        else:
            pts = max(0, pts - pontuacao_inicial / tries)

            if lucky > valor:
                print(f'{VERMELHO}FALHASTE! {AZUL}O número é maior!{RESET}')

            else:
                print(f'{VERMELHO}FALHASTE! {AZUL}O número é menor!{RESET}')
            
            if tries-attempt != 0:
                print(
                    f'{AMARELO}Restam apenas '
                    f'{VERMELHO}{tries - attempt} '
                    f'{AMARELO}tentativas.{RESET}'
                )

    else:
        print(f'{VERMELHO}GAME OVER!{RESET}')
        print(f'{AZUL}O número sortudo era: {lucky}{RESET}')

    print(f'{CIANO}Pontuação final: {pts:.0f}{RESET}')


if __name__ == "__main__":
    main()
