# -*- coding: utf-8 -*-
"""
Created on Tue Mar 16 05:34:53 2021

@author: Chandrica
"""


def removeAll(source, size, element):
    
    t=0
    
    for j in source:
        if j == element:
           t+=1
    
    s=0
    while s<t:
        i=0
        while i < size:
               
            if source[i] == element: 
            
                while i<size:
                    source[i] = source[i+1]
                    i+=1
            i+=1
        s+=1
    
    print (source)
       
source=[10, 2, 30, 2, 50, 2, 2, 0, 0]
removeAll(source, 7, 2)