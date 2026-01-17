import sys
from heapq import *
from collections import defaultdict

sys.stdin = open('input_lab4.4.txt','r')
sys.stdout = open('output4.txt','w')

def Network(info, start, N):
    graph = defaultdict(dict)
    for source,dest,w in info:
        graph[source][dest]=w

    distt={i:float("-inf")for i in range(1,N+1)}
    distt[start]=0
    maxq=[(-1*0, start)]
    heapify(maxq)
    visited=[False]*(N+1)
    prev=[None]*(N+1)
    while maxq:
        cdis, cver = heappop(maxq)
        if visited[cver]== True:
            continue
        visited[cver]=True

        for neighbour in graph[cver]:
            if cver == source:
                alt = graph[cver][neighbour]
            else:
                alt = min(-1*cdis,graph[cver][neighbour])
            if alt > distt[neighbour]:
                distt[neighbour] = alt
                prev[neighbour]=cver
                heappush(maxq,(-1*alt,neighbour))
    return(distt)

info=[]
P=int(input(''))
for i in range(0,P):
    fl=input('')
    nm=[int(num) for num in fl.split()]
    N=nm[0]
    M=nm[1]
    if N==1 and M==0:
        print("0")
        s=int(input(''))
    else:
        for j in range(0,M):
            uv=input('')
            weight=tuple(map(int, uv.split(' ')))
            info.append(weight)
        Q=int(input(''))
        rate=(Network(info,Q,N))
        for k in rate:
            if rate[k]==float("-inf"):
                print("-1"," ",end='')
            else:
                print(rate[k]," ",end='')
        print("")
