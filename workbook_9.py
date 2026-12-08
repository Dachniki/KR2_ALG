"""Рабочая тетрадь №9. Эйлеровы/гамильтоновы циклы и CPP."""
from collections import defaultdict, deque
from itertools import combinations
import heapq
def degrees(vertices,edges):
    d={v:0 for v in vertices}
    for u,v,*_ in edges:d[u]+=1;d[v]+=1
    return d
def euler(vertices,edges,start=None):
    adj={v:[] for v in vertices}
    for i,(u,v,*_) in enumerate(edges):adj[u].append((v,i));adj[v].append((u,i))
    if start is None:start=next((v for v in vertices if adj[v]),vertices[0])
    used=set();stack=[start];path=[]
    while stack:
        u=stack[-1]
        while adj[u] and adj[u][-1][1] in used:adj[u].pop()
        if not adj[u]:path.append(stack.pop())
        else:
            v,i=adj[u].pop()
            if i not in used:used.add(i);stack.append(v)
    return path[::-1] if len(used)==len(edges) else None
def dijkstra(g,s):
    d={v:float("inf") for v in g};d[s]=0;p={};q=[(0,s)]
    while q:
        x,u=heapq.heappop(q)
        if x!=d[u]:continue
        for v,w in g[u]:
            if x+w<d[v]:d[v]=x+w;p[v]=u;heapq.heappush(q,(d[v],v))
    return d,p
def task1():
    v=list("ABCDEFG")
    e=[("A","B"),("A","C"),("A","D"),("B","C"),("B","E"),("C","D"),
       ("C","E"),("C","F"),("D","F"),("E","F"),("E","G"),("F","G")]
    d=degrees(v,e);odd=[x for x in v if d[x]%2]
    print("Задание 1. Степени:",d,"нечётные:",odd)
    print("Тип:", "эйлеров" if not odd else "полуэйлеров" if len(odd)==2 else "не эйлеров и не полуэйлеров")
    if len(odd) in (0,2):print("Эйлеров маршрут:",euler(v,e,odd[0] if odd else v[0]))
def task2():
    v=list("ABCDEFG")
    # Взвешенные дороги по схеме CPP; каждое ребро неориентированное
    e=[("A","B",6),("A","C",3),("A","D",8),("B","D",5),("B","E",4),
       ("C","D",2),("C","F",7),("D","E",3),("D","F",6),("E","F",4),("E","G",5),("F","G",2)]
    g={x:[] for x in v}
    for u,w,c in e:g[u].append((w,c));g[w].append((u,c))
    odd=[x for x,d in degrees(v,e).items() if d%2]
    print("Задание 2. Нечётные вершины:",odd)
    paths={}
    for s in odd:paths[s]=dijkstra(g,s)
    best=None
    def pairings(items):
        if not items:yield [];return
        a=items[0]
        for i in range(1,len(items)):
            b=items[i]
            for rest in pairings(items[1:i]+items[i+1:]):yield [(a,b)]+rest
    for pairs in pairings(odd):
        cost=sum(paths[a][0][b] for a,b in pairs)
        if best is None or cost<best[0]:best=(cost,pairs)
    print("Лучшее паросочетание:",best)
    base=sum(w for _,_,w in e)
    print("Длина исходных рёбер:",base,"дублирование:",best[0],"итог CPP:",base+best[0])
    # Для построения полного эйлерова цикла дублируемые кратчайшие пути добавляются к мультиграфу.
    mult=list(e)
    for a,b in best[1]:
        dist,prev=paths[a];path=[b];cur=b
        while cur!=a:cur=prev[cur];path.append(cur)
        path=path[::-1]
        for x,y in zip(path,path[1:]):
            w=next(w for z,t,w in e if (z==x and t==y) or (z==y and t==x))
            mult.append((x,y,w))
    print("Эйлеров цикл расширенного графа:",euler(v,mult))
def task3():
    v=list("ABCDEF")
    e=[("A","B"),("A","C"),("A","F"),("B","C"),("B","D"),("C","D"),("C","E"),("D","E"),("D","F"),("E","F")]
    adj={x:set() for x in v}
    for a,b in e:adj[a].add(b);adj[b].add(a)
    path=["A"]
    def backtrack(u):
        if len(path)==len(v):return path[:] if path[0] in adj[u] else None
        for x in sorted(adj[u]-set(path)):
            path.append(x);r=backtrack(x)
            if r:return r
            path.pop()
        return None
    cycle=backtrack("A");d=degrees(v,e)
    print("Задание 3. Степени:",d,"цикл:",cycle)
    print("Условие Дирака:",all(x>=len(v)/2 for x in d.values()),"сложность перебора O((n-1)!).")
if __name__=="__main__":
    task1();print();task2();print();task3()
