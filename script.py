# Funções
# Para organizar o código
# Para reaproveitamento
# Primo pobre do microserviço

# Sintaxe
# def nome_funcao(parametros separados por vírgula):
#   Instruções
#   return expressao

# 1o passo é a definição da função
# 2o passo é o uso da função

print('Funções')
print('Função simples')
# 1o passo
def olamundo ():
    print("Ola Mundo")

# 2o passo
olamundo()

# Função com parametros
# A gente define o parametro apenas dizendo o seu nome
# Nao precisamos definir o tipo do parametro

print('\nFunção com parametro e uso posicional')
def soma (p1, p2):
    total = p1 + p2
    print(total)
print('O total é:', end=' ')
soma(5, 6)

print('\nFunção com parametro e uso nomeado')
def subtracao(p1, p2):
    total = p1 - p2
    print(total)
print('Posicional')
print('O total é:', end=' ')
subtracao(5, 6)

print('Nomeado')
print('O total é:', end=' ')
subtracao(p2 = 8, p1 = 5)


# Escopo
# No python e em qualquer linguagem há uma discussão sobre escopo
# O escopo é a VISIBILIDADE da variável
# Existem variáveis de ESCOPO GLOBAL e variáveis de ESCOPO LOCAL
# No escopo GLOBAL, as variáveis são definidas no programa principal

clima = 'inverno' #O clima é de ESCOPO GLOBAL
def MostraClima():
    print(f'O clima de hoje é de {clima}')
# percebemos que mesmo DENTRO DA FUNÇÃO conseguimos acessar
# o valor da variável clima
MostraClima()

# A unica regra é que a variável global não pode estar definida
# DEPOIS DA FUNÇÃO


def MostraClima2():
# percebemos que mesmo DENTRO DA FUNÇÃO conseguimos acessar
# o valor da variável clima
    print(f'O clima de hoje é de {clima2}')
# se usarmos a função antes de definir a variável GLOBAL
# ela apresenta um erro
MostraClima2()
clima2 = 'verão'

# Em outras linguagens mesmo definindo a variável antes da chamada
# da função, ela não funcionaria
MostraClima2()
clima2 = 'verão

# e se nós tivessemosuma variável que fosse definida DENTRO DA FUNÇÃO? ou seja,
# ESCOPO LOCAL
# será que conseguiriamos ver o valor delano programa principal
def MostraTemperatura():
    temperatura = 13
    print(f'A temperatura hoje é de{temperatura} graus')
MostraTemperatura()

def DefineTemperatura():
    temp = 14

print(f'A temperatura é de {temp}')
