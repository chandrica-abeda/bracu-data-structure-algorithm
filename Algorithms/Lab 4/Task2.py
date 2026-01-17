from collections import defaultdict
from heapq import heappush, heappop
from typing import TextIO, List, Union, Generator


def read_ints(s: str) -> Union[
    tuple[int],
    tuple[int, int],
    tuple[int, int, int],
]:
    rv = []
    for v in s.strip().split():
        rv.append(int(v))
    return tuple(rv)


class Graph:
    def __init__(self, edge_list: List[tuple[int, int, int]], simple: bool = True, source: int = None):
        nodes = set()
        self.__graph = defaultdict(lambda: defaultdict(int))
        self.__source = None
        if source:
            self.__source = source

        for u, v, w in edge_list:
            self.__graph[u][v] = w
            if simple:
                self.__graph[v][u] = w
            nodes.add(u)
            nodes.add(v)
        self.__n_edges = len(nodes)

    def to_edge_list(self) -> Generator[tuple[int, int, int], None, None]:
        for u, vw in self.__graph.items():
            for v, w in vw.items():
                yield u, v, w

    def neighbours(self, vtx: int) -> List[tuple[int, int]]:
        return list(self.__graph[vtx].items())

    def edge_weight(self, vtx1: int, vtx2: int) -> int:
        return self.__graph[vtx1][vtx2]

    def dimension(self) -> tuple[int, int]:
        return len(self.__graph), self.__n_edges

    def __str__(self):
        return '\n'.join([f'{{{u}, {v}}}: {w}' for u, v, w in self.to_edge_list()])

    @classmethod
    def from_edge_list_stream(cls, stream: TextIO, source_included: bool = False, **kwargs):
        _, n_edges = read_ints(stream.readline().strip())
        edge_list = [read_ints(stream.readline()) for _ in range(n_edges)]
        if source_included:
            kwargs['source'] = read_ints(stream.readline().strip())

        return Graph(edge_list, **kwargs)


class Dijkstra:
    def __init__(self, graph: Graph = None):
        self.graph = graph
        self.visited = set()
        self.parents = {}
        self.heap: List[tuple[int, int]] = []

    def enqueue(self, v: tuple[int, int]):
        heappush(self.heap, v)

    def dequeue(self) -> tuple[int, int]:
        return heappop(self.heap)

    def __shortest_path(self, src, dst) -> List[int]:
        parent = self.parents[src]
        if parent == dst:
            return [src, parent]
        return [src] + self.__shortest_path(parent, dst)

    def solve(self) -> List[int]:
        dist = defaultdict(lambda: float('inf'))
        dist.update({1: 0})
        self.enqueue((0, 1))
        while self.heap:
            uw, u = self.dequeue()
            if u in self.visited:
                continue
            self.visited.add(u)
            for v, vw in self.graph.neighbours(u):
                if dist[v] > dist[u] + vw:
                    vw += dist[u]
                    self.enqueue((vw, v))
                    dist[v] = vw
                    self.parents[u] = v

        dest = self.graph.dimension()[0]
        if dest == 1:
            return [1]
        return self.__shortest_path(1, dest)


if __name__ == '__main__':
    with open('input_lab4.txt') as f:
        n_cases = int(f.readline().strip())
        #print(n_cases)
        with open('output2.txt', 'w') as out:
            for i in range(n_cases):
                #print(i)
                input_graph = Graph.from_edge_list_stream(f)
                #print(input_graph)
                path = Dijkstra(input_graph).solve()
                print(' '.join([str(i) for i in path]), file=out)
