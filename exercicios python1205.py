
# # Ex 1
#
# def resultado(nota1, nota2):
#
#     media = (nota1 + nota2) / 2
#
#     if media >= 6:
#         return "Você foi Aprovado!"
#     else:
#         return "Você foi Reprovado!"
#
# n1 = float(input("Digite a primeira nota: "))
# n2 = float(input("Digite a segunda nota: "))
#
# print(resultado(n1, n2))
#
# # Ex 2
#
# def poligono(lados):
#
#     if lados == 3:
#         return "TRIÂNGULO"
#
#     elif lados == 4:
#         return "QUADRILÁTERO"
#
#     elif lados == 5:
#         return "PENTÁGONO"
#
#     else:
#         return "VALOR INVÁLIDO"
#
#
# num = int(input("Digite o número de lados: "))
#
# print(poligono(num))

# Ex 3

# num = int(input("Digite um número: "))
#
# dobro = num * 2
# print(dobro)

# Ex 4

# Ex 8


def menu():
    print('\nCalculadora:')
    print('1 - Adição')
    print('2 - Subtração')
    print('3 - Multiplicação')
    print('4 - Divisão')
    print('5 - Sair do programa')

    opcao = int(input('Selecione sua opção: '))
    return opcao


def adicao(a, b):
    return a + b


def subtracao(a, b):
    return a - b


def multiplicacao(a, b):
    return a * b


def divisao(a, b):
    if b == 0:
        return 'Não é possível dividir por zero!'
    return a / b


opcao = 0

while opcao != 5:
    opcao = menu()

    if opcao >= 1 and opcao <= 4:
        num1 = float(input('Digite o primeiro número: '))
        num2 = float(input('Digite o segundo número: '))

        if opcao == 1:
            print('Resultado:', adicao(num1, num2))

        elif opcao == 2:
            print('Resultado:', subtracao(num1, num2))

        elif opcao == 3:
            print('Resultado:', multiplicacao(num1, num2))

        elif opcao == 4:
            print('Resultado:', divisao(num1, num2))

    elif opcao == 5:
        print('Programa encerrado')

    else:
        print('Opcao invalida. Tente novamente')