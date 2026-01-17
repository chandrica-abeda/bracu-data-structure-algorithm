# -*- coding: utf-8 -*-
"""
Created on Tue Mar 16 05:35:05 2021

@author: Chandrica
"""

def splitArray(n):

    sum1=0
    sum2=0
    
    listA=[None]*n

    for i in range(n):
        listA[i] = int(input("Enter value: "))
        
    #print(listA)
    
    for i in range(1,n,1):
      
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
        
        
print(splitArray(int(input("Enter the number of elements of array A:"))))

