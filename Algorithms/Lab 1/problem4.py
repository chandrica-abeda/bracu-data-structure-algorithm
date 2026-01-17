# -*- coding: utf-8 -*-
"""
Created on Sun Jun 27 21:43:59 2021

@author: Chandrica
"""

input_text= open('input4.txt', 'r')
input_text = input_text.read().split('\n')
n= int(input_text[0])
A=[]
B=[]

C = [[0 for j in range(n)]for i in range(n)]

for i in range (len(input_text)):
    x = input_text[i].split(' ')
    if n-3 < i < n+1:
        x = [int(y) for y in x]
        A.append(x)
    elif n-1 < i < len(input_text):
        x = [int(y) for y in x]
        B.append(x)
        
print(A)
print(B)

for i in range(0,n):
    for j in range(0,n):
        for k in range(0,n):
            C[i][j] = C[i][j]+ A[i][k] * B[k][j]

print(C)