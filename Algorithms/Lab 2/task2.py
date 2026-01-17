# -*- coding: utf-8 -*-
"""
Created on Sun Jul  4 23:32:11 2021

@author: Chandrica
"""


#Task_2

def selection_sort(a, m):
  for i in range(len(a)):
    minm = i
    for j in range(i+1,len(a)):
      if a[j] < a[minm]:
        minm = j
    a[i], a[minm] = a[minm], a[i]

    with open('output2.txt', 'w') as output:
        for i in range(m):
            print(a[i], file=output, end=' ')
        print(file=output)


if __name__ == '__main__':
    with open('input2.txt') as i_handler:
        n, m = [int(i) for i in i_handler.readline().strip().split()]
        a = [int(i) for i in i_handler.readline().strip().split()]

    selection_sort(a, m)
    