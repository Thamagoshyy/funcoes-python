numero1 = 20
numero2 = 5

def somar(n1, n2):
    return n1 + n2

def subtrair(n1, n2):
    return n1 - n2

def multiplicar(n1, n2):
    return n1 * n2

def dividir(n1, n2):
    return n1 / n2

def porcentagem(valor, percentual):
    return (valor * percentual) / 100


print("Soma:", somar(numero1, numero2))
print("Subtração:", subtrair(numero1, numero2))
print("Multiplicação:", multiplicar(numero1, numero2))
print("divisão:", dividir(numero1, numero2))
print(f"{10}% de {200} é,", porcentagem(200, 10))