# -*- coding: utf-8 -*-
"""
Created on Tue Mar 16 05:06:22 2021

@author: Chandrica
"""


source = [10, 20, 30, 40, 50, 60]

def shiftLeft(source, k):
    i=0
    while i< len(source) - k:
        source[i] = source[i+k]
        i+=1
    
    i= len(source) - k
    while i< len(source):
        source[i] = 0
        i+=1
        
    print(source)
    
shiftLeft(source, 3)
