with open("codigo_gigante.py", "w", encoding="utf-8") as f:
    f.write('n = int(input("Digite um número: "))\n\n')

    for i in range(1, 1000):

        if i == 1:

            f.write(f"if n == {i}:\n")

        else:

            f.write(f"elif n == {i}:\n")

        if i % 2 == 0:

            f.write(f'    print("{i} = par")\n')

        else:

            f.write(f'    print("{i} = impar")\n')

    f.write("else:\n    print('Número fora do intervalo')\n")
