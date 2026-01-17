# -*- coding: utf-8 -*-
"""
Created on Mon Jul 26 15:29:15 2021

@author: Chandrica
"""


from collections import defaultdict
#from pprint import pprint


def read_int_line(stream):
    return int(stream.readline().strip())


def simple_graph(filename):
    with open(filename) as file:
        ver = read_int_line(file)
        edge = read_int_line(file)
        graph = defaultdict(list)
        for ver in range(edge):
            ep1, ep2 = [int(i) for i in file.readline().split()]
            graph[ep1].append(ep2)
           
    print(graph)
    return graph


def bfs(graph, start_node, end_node):
    visited = {start_node}
    q = [start_node]

    printed = []
    while q:
        top, q[:] = q[0], q[1:]
        printed.append(top)
        if top == end_node:
            break

        for neighbour in graph[top]:
            if neighbour not in visited:
                visited.add(neighbour)
                q.append(neighbour)

    with open('output2.txt', 'w') as f:
        print('Places:', *printed, file=f)


dfs_visited = set()
dfs_printed = []


def dfs_visit(graph, node):
    dfs_visited.add(node)
    dfs_printed.append(node)
    if node not in graph:
        return
    for node in graph[node]:
        if node not in dfs_visited:
            dfs_visit(graph, node)


def dfs(graph, end_node):
    dfs_visited.clear()
    dfs_printed.clear()
    for node in graph.keys():
        if node not in dfs_visited:
            dfs_visit(graph, node)

    with open('output.txt', 'w') as f:
        print('Places:', end='', file=f)
        for node in dfs_printed:
            print('', node, end='', file=f)
            if node == end_node:
                print()
                break


if __name__ == '__main__':
    graph = simple_graph("input_lab3.txt")
    #bfs(graph, 1, 10)
    #dfs(graph, 10)
    print(graph)