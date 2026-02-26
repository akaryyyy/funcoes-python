print("\n --- Sistema de calculadora da empresa Devoc Technology --- \n")

def soma(n1, n2):
    return n1 + n2

print(f"O resultado da soma é: {soma(25, 5)}")


def subtracao(n1, n2):
    return n1 - n2

print(f"O resultado da subtração é: {subtracao(10, 5)}")

def multiplicacao(n1, n2):
    return n1 * n2

print(f"O resultado da multiplicação é: {multiplicacao(75, 2)}")

def divisao(n1, n2):
    return n1 / n2

print(f"O resultado da divisão é: {divisao(4, 2)}")

def porcentagem(valor, percentual):
    return valor * percentual / 100


resultado = porcentagem(200, 10)
print(f"Resultado de 10% de 200 é: {resultado}")