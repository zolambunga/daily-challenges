#def main():
#    hello()
#    print('este é o tempo de deixar as coisas claras para o')
#    hello("josé")

#def hello(name='ninguem'):
#    print(name)


def verificar(l1, l2, l3):
    return l1+l2 > l3 and l2+l3>l1 and l3+l1>l2


def main():
    try:
        l1 = int(input('insira o valor do primeiro lado: '))
        l2 = int(input('insira o valor do segundo lado: '))
        l3 = int(input('insira o valor do terceiro lado: '))
        print(f'A afirmação de que este é um triângulo válido é:{verificar(l1,l2,l3)}')
    except ValueError:
        print('Insira NÚMEROS apenas')

main()
