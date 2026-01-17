# -*- coding: utf-8 -*-
"""
Created on Sun Jul  4 21:46:15 2021

@author: Chandrica
"""

#Task_1

def bubbleSort(m):
    for i in range(len(m)):
        is_sorted = True    
        for j in range(len(m) - i - 1):
            if m[j] > m[j + 1]:
                m[j + 1], m[j] = m[j], m[j + 1]
                is_sorted = False
        if is_sorted:
            break 
        
        # Here we are assigning a variable is_sorted to be false everytime the elements of a list is swapped.
        # In this was we can see if the sorting is completed even without entering the secomd loop for the last time.
        # If the variavbe remains True, this means this did not enter the second loop 
        # This will break the loop and print
        # Which improves the time complexity for the best case.

    with open('output1.txt', 'w') as output:
        for i in m:
            print(i, file=output, end=' ')
        print(file=output)


if __name__ == '__main__':
    with open('input1.txt') as input_file:
        n = int(input_file.readline().strip())
        m = [int(i) for i in input_file.readline().strip().split()]

    bubbleSort(m)