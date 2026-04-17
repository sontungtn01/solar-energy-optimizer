import heapq

INF = 10**9

class Node:
    def __init__(self, node, weight):
        self.node   = node
        self.weight = weight
    
    def __lt__(self, other):
        return self.weight < other.weight  # so sánh theo weight — Min-Heap

def dijkstra(graph, V, s):
    dist = [INF] * V
    dist[s] = 0
    
    pq = [Node(s, 0)]
    
    while pq:
        top = heapq.heappop(pq)
        u = top.node
        w = top.weight
        
        for v, weight in graph[u]:
            if dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                heapq.heappush(pq, Node(v, dist[v]))
    
    return dist

def main():
    n, m, s, t = map(int, input().split())
    
    graph = [[] for _ in range(n)]
    
    for _ in range(m):
        u, v, w = map(int, input().split())
        graph[u].append((v, w))
        graph[v].append((u, w))
    
    dist = dijkstra(graph, n, s)
    
    if dist[t] == INF:
        print("No path")
    else:
        print(dist[t])

main()