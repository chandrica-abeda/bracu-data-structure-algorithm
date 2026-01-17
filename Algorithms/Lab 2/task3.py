# -*- coding: utf-8 -*-
"""
Created on Sun Jul  4 23:48:16 2021

@author: Chandrica
"""


def insertion_sort(a):
    for i in range(len(a)):
        key1 = a[i]
        j = i - 1
        while j >= 0 and key1 > a[j]:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key1

    # a.reverse()
    with open('output3.txt', 'w') as output:
        for _, student_id in a:
            print(student_id, file=output, end=' ')
        print(file=output)


if __name__ == '__main__':
    with open('input3.txt') as input_file:
        n = int(input_file.readline().strip())
        ids = [int(i) for i in input_file.readline().strip().split()]
        marks = [int(i) for i in input_file.readline().strip().split()]

        mark_id_map = list(zip(marks, ids))

        insertion_sort(mark_id_map)