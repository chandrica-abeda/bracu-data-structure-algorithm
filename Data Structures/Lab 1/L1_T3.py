# -*- coding: utf-8 -*-
"""
Created on Tue Mar 16 05:34:41 2021

@author: Chandrica
"""


def remove(source, size, idx):
    i= idx
    while i<size:
        source[i] = source[i+1]
        i+=1
    
    i= size
    while i<len(source):
        source[i] = 0
        i+=1
 
    print(source)
    
source = [10, 20, 30, 40, 50, 0, 0]
remove(source, 5, 4)
