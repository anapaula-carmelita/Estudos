#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'matrixRotation' function below.
#
# The function accepts following parameters:
#  1. 2D_INTEGER_ARRAY matrix
#  2. INTEGER r
#

def matrixRotation(matrix, r):
    n = len(matrix)
    m = len(matrix[0])
    camada = []
    camadas = []
    c = 0
    
    while c < min(m, n) // 2:
        topo = c
        base = n - 1 - c
        esq = c
        dire = m - 1 - c
        
        camada = matrix[topo][esq:dire+1]
        i = topo + 1
        while i < base + 1:
            camada.append(matrix[i][dire])
            i += 1
        
        lista = matrix[base][esq:dire]
        camada += lista[::-1]
        
        i = base - 1
        while i >= topo + 1:
            camada.append(matrix[i][esq])
            i -= 1
        
        k = r % len(camada)
        lista = camada[k:] + camada[:k]
        camadas.append(lista)
        
        
        tamanho_topo = dire - esq + 1
        
        matrix[topo][esq:dire+1] = lista[:tamanho_topo] 
        
        i = topo + 1
        i_lista = tamanho_topo
        while i < base + 1:
            matrix[i][dire] = lista[i_lista]
            i += 1
            i_lista += 1
        
        i = dire - esq
        tmp = lista[i_lista:i_lista+i]
        matrix[base][esq:dire] = tmp[::-1]
        
        i_lista += i
        i = base - 1
        while i >= topo + 1:
            matrix[i][esq] = lista[i_lista]
            i -= 1
            i_lista += 1
        c += 1
    
    
    for linha in matrix:
        print(*linha)
     
        

if __name__ == '__main__':
    first_multiple_input = input().rstrip().split()

    m = int(first_multiple_input[0])

    n = int(first_multiple_input[1])

    r = int(first_multiple_input[2])

    matrix = []

    for _ in range(m):
        matrix.append(list(map(int, input().rstrip().split())))

    matrixRotation(matrix, r)
