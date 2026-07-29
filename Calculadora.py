from colorama import Fore, Back, Style
def linha():
    print("=" * 25)
def reset():
        print(Style.RESET_ALL, end="")
linha()
print(Fore.CYAN +"CALCULADORA".center(25))
reset()
linha()
while True:
    op = int(input(""" Escolha uma opção:
    1- Adição.
    2- Subtração.
    3- Multiplicação.
    4- Divisão.
    5- Sair.
    """))
    match op:
        case 1:
            linha()
            print(Fore.BLUE +"ADIÇÃO".center(24))
            reset()
            n1 = float(input("Digite o primeiro valor: "))
            n2 = float(input("Digite o segundo valor: "))
            print("Total é:"+ Style.BRIGHT + f" {n1 + n2}")
            reset()
            linha()
        case 2:
            linha()
            print(Fore.MAGENTA +"SUBTRAÇÃO".center(24))
            reset()
            n1 = float(input("Digite o primeiro valor: "))
            n2 = float(input("Digite o segundo valor: "))
            print("Total:" + Style.BRIGHT + f" {n1 - n2}")
            reset()
            linha()

        case 3:
            linha()
            print(Fore.YELLOW +"MULTIPLICAÇÃO".center(24))
            reset()
            n1 = float(input("Digite o primeiro valor: "))
            n2 = float(input("Digite o segundo valor: "))
            print("Total é: "+ Style.BRIGHT + f"{n1 * n2}")
            reset()
            linha()
        case 4:
            linha()
            print(Fore.GREEN +"DIVISÃ0".center(24))
            reset()
            n1 = float(input("Digite o primeiro valor: "))
            n2 = float(input("Digite o segundo valor: "))
            if n2 == 0:
                print("ERRO: Divisão por zero não permitida!")
            else:
                print("Resultado:"+ Style.BRIGHT + f" {n1 / n2:.2f}")
                reset()
            linha()
        case 5:
            print(Style.BRIGHT +"Saindo do programa...")
            reset()
            break
        case _:
            print(Fore.BLACK + Back.RED + "=====Opção invalida!=====".center(24))
            reset()