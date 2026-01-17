# -*- coding: utf-8 -*-
"""
Created on Sun Jun 27 21:31:57 2021

@author: Chandrica
"""

#Task_1

def isParity(val):
    
    global count_no, count_odd, count_even, is_parity
    
    if "." in val :
        is_parity = val + " cannot have parity and "
        count_no +=1
        
    elif val is None :
        is_parity = "There is no parity and "
        count_no +=1
    
    elif (int(val) % 2 == 0):
        is_parity = str(val) + " has even parity and "
        count_odd +=1 
    
    else:
        is_parity = str(val) + " has odd parity and "
        count_even +=1
        
    return is_parity
    

def isPalindrome(string):
    
    global palindrome_y, palindrome_not, is_palindrome
    
    if string is None:
        is_palindrome = "not a palindrome"
        #return is_palindrome

    else:
        n = len(string)
        for i in range (n//2):
            if string[i] != string[n-1-i]:
                is_palindrome = string + " is not a palindrome"
                palindrome_not +=1
                return is_palindrome
            
            i+=1 
        is_palindrome = string + " is a palindrome"
        palindrome_y +=1
        
        return is_palindrome
    
global count_no
global count_odd
global count_even
global palindrome_y
global palindrome_not
global is_parity
global is_palindrome

count_no = 0
count_odd = 0
count_even = 0
palindrome_y = 0
palindrome_not = 0
is_parity = " "
is_palindrome = " "

input_text = open('input.txt', 'r')
input_line = input_text.readlines()
output = open('output.txt', 'w')
record = open('record.txt', 'w')

p= len(input_line)

for i in range (p):
    line1 = input_line[i]
    l = line1.split()
    print(l)

    if len(l)==1:
        isParity(l[0])
        isPalindrome(None)
    else:
        isParity(l[0])
        isPalindrome(l[1])
        
    output.write(is_parity + is_palindrome+ '\n')
    
odd_per = int(count_odd/p*100)
even_per = int(count_even/p*100)
no_per = int(count_no/p*100)  
palin_per = int(palindrome_y/p*100) 
nopalin_per = int(palindrome_not/p*100)

record.write("Percentage of odd parity: " + str(odd_per) + '%\n')
record.write("Percentage of even parity: "+ str(even_per) +'%\n')
record.write("Percentage of no parity: "+ str(no_per) + '%\n')
record.write("Percentage of palindrome: "+ str(palin_per) + '%\n')
record.write("Percentage of non-palindrome: "+ str(nopalin_per) + '%\n')
        
