import os
import random


def criar_num(ini, fim, qtd):
    lst_num = [random.randint(ini, fim) for i in range(qtd)]
    return lst_num


def somar(num1, num2):
    plus = (num1 + num2)
    return plus


def diminuir(num1, num2):
    dimi = (num1 - num2)
    return dimi


def multiplicar(num1, num2):
    multi = (num1 * num2)
    return multi


def divisao(num1, num2):
    divi = (num1 / num2)
    return divi


inicio = 1
final = 10
quantidade = 2
list_num = criar_num(inicio, final, quantidade)
print(list_num)

somando = somar(list_num[0], list_num[1])
print(somando)

diminuindo = diminuir(list_num[0], list_num[1])
print(diminuindo)

multiplicando = multiplicar(list_num[0], list_num[1])
print(multiplicando)

dividindo = divisao(list_num[0], list_num[1])
print(dividindo)
