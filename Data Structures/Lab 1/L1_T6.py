# -*- coding: utf-8 -*-
"""
Created on Tue Mar 16 05:36:04 2021

@author: Chandrica
"""

def arraySeries(n):

    m=n*n
    listA=[0]*m
    
    i=0
    j=1
    l=-1
    
    while i<n:
        
        for k in range (m-1,l,-n):
            listA[k]=j
            
        j+=1
        i+=1
        m-=1
        l+=n
          
    print(listA)
        
arraySeries(int(input("Enter n: ")))
