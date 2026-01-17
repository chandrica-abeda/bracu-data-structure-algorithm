# -*- coding: utf-8 -*-
"""
Created on Sun Mar 21 01:44:26 2021

@author: Chandrica
"""


def palindrome(source, start, size):
  l= len(source)
  m= start
  n= (start + size - 1) % l
  i=0
  match=0
  while i < size//2 :
    if n== -1:
      n= l - 1
      if source[m] == source[n]:
        match+=1
        m = (m+ 1) % l
        n-=1
    else:
      if source[m] == source[n]:
        match+=1
        m = (m+ 1) % l
        n-=1
    i+=1
  if match== size//2:
    print("True")
  else:
    print("False")

source= [30, 20, 10, 0, 0, 0, 10, 20, 30]
palindrome(source, start= 6, size= 6)
