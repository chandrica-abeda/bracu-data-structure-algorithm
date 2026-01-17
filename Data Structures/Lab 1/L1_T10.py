# -*- coding: utf-8 -*-
"""
Created on Fri Mar 26 14:38:54 2021

@author: Chandrica
"""


def common(source_1, source_2, start_1, size_1, start_2, size_2):
  i= start_1
  count_1= 0
  final= []
  while count_1 < size_1:
    j= start_2
    count_2= 0
    while count_2 < size_2:
      if source_1[i] == source_2[j]:
        final.append(source_1[i])
      j= (j+1)% len(source_2)
      count_2+=1
    i= (i+1)% len(source_1)
    count_1+=1
  
  print(final)

source_1= [40, 50, 0, 0, 0, 10, 20, 30]
source_2= [10, 20, 5, 0, 0, 0, 0, 0, 5, 40, 15, 25]
common(source_1, source_2, start_1= 5, size_1= 5, start_2= 8, size_2= 7)