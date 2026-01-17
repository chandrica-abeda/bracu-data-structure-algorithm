# -*- coding: utf-8 -*-
"""
Created on Wed Mar 17 06:58:48 2021

@author: Chandrica
"""


def bunchCount(n):
    
    listA=[0]*n
    
    for i in range(n):
        listA[i] = int(input("Enter value: "))
    
    #print(listA)
    
    bunch= 1
    count=1
    maxim= 0
    element= 0
      
    for i in range(n-1):
            
        if listA[i] == listA[i+1]:
            bunch+=1
             
        else:
            bunch= 1
            count= 1
                         
        if bunch> 1:
            count+=1
            #bunch=1
            #print(count)
        
        if count >= maxim:
            maxim= count
                    
          
    print(maxim)
        
                    
bunchCount(int(input("Enter n: ")))
