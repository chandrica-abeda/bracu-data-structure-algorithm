# -*- coding: utf-8 -*-
"""
Created on Tue Mar 16 05:25:18 2021

@author: Chandrica
"""

def rotateLeft(source, k):
    i=1
    while i<=k:
        temp= source[0]
        j= 1
        
        while j < len(source):
            source[j-1] = source[j]
            j+=1
            
        source[len(source)-1]= temp
        
        i+=1
        
    print(source)
    
source = [10, 20, 30, 40, 50, 60]    
rotateLeft(source, 2)
