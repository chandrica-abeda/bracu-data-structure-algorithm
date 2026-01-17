# -*- coding: utf-8 -*-
"""
Created on Wed Mar 17 15:20:27 2021

@author: Chandrica
"""


def repetition(n):

    sum1=0
    sum2=0
    
    listA=[None]*n

    for i in range(n):
        listA[i] = int(input("Enter value: "))
        
    #print(listA)
    
    for i in range(0,n,1):
      
        for j in range(n):
            
            if j<i:
                sum1+= listA[j]
            
            elif j>=i:
                sum2+= listA[j]
                
        
        #print(sum1)
        #print(sum2)
                
        if sum1==sum2:
            return True
            
        else:
            sum1=0
            sum2=0
            
  
    return False
        
        
print(repetition(int(input("Enter the number of elements of array:"))))