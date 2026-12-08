"""Рабочая тетрадь №7. Алгоритм A*."""
import heapq, math

def astar(graph,start,goal,h):
    q=[(h(start),0,start)]; dist={start:0}; prev={}; explored=[]
    while q:
        f,g,u=heapq.heappop(q)
        if g!=dist.get(u): continue
        explored.append(u)
        if u==goal:
            path=[u]
            while u in prev: u=prev[u]; path.append(u)
            return path[::-1],g,explored
        for v,w in graph[u]:
            ng=g+w
            if ng<dist.get(v,float("inf")):
                dist[v]=ng; prev[v]=u; heapq.heappush(q,(ng+h(v),ng,v))
    return None,float("inf"),explored

def dijkstra(graph,start,goal):
    return astar(graph,start,goal,lambda _:0)

def task1():
    edges=[("A","B",3),("A","C",5),("B","E",7),("B","D",4),("E","D",3),
           ("E","H",5),("D","C",2),("D","G",8),("C","F",6),("F","G",4),
           ("H","G",2),("H","T",6),("G","T",7)]
    g={v:[] for v in "ABCDEFGHT"}
    for u,v,w in edges: g[u].append((v,w)); g[v].append((u,w))
    # Координаты приближены по расположению вершин на схеме
    xy={"A":(0,2),"B":(1,1),"C":(1,3),"D":(2,2),"E":(2,0),
        "F":(2,4),"G":(3,3),"H":(3,0),"T":(4,1)}
    h=lambda v: abs(xy[v][0]-xy["T"][0])+abs(xy[v][1]-xy["T"][1])
    pa,ca,ea=astar(g,"A","T",h); pd,cd,ed=dijkstra(g,"A","T")
    print("Задание 1. A*:",pa,ca,"исследовано:",ea)
    print("Дейкстра:",pd,cd,"исследовано:",ed)

def task2():
    maze=["...#....",".#.#.##.",".#....#.",".####.#.","....#...","###.###.","........",".#####.."]
    start=(0,0); goal=(7,7)
    def search(kind):
        heuristic=(lambda p: abs(p[0]-7)+abs(p[1]-7)) if kind=="manhattan" else ((lambda p: math.hypot(p[0]-7,p[1]-7)) if kind=="euclidean" else (lambda p: 0))
        q=[(heuristic(start),0,start)]; dist={start:0}; prev={}; seen=[]
        while q:
            f,g,u=heapq.heappop(q)
            if g!=dist.get(u): continue
            seen.append(u)
            if u==goal:
                path=[u]
                while u in prev: u=prev[u]; path.append(u)
                return path[::-1],g,seen
            r,c=u
            for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                v=(r+dr,c+dc)
                if 0<=v[0]<8 and 0<=v[1]<8 and maze[v[0]][v[1]]!="#":
                    ng=g+1
                    if ng<dist.get(v,999):
                        dist[v]=ng; prev[v]=u; heapq.heappush(q,(ng+heuristic(v),ng,v))
        return None,float("inf"),seen
    for mode in ("manhattan","euclidean"):
        p,c,e=search(mode); print(f"Задание 2. {mode}: путь={p}; длина={c}; исследовано={len(e)}")
    p,c,e=search("manhattan"); _,_,ed=search("zero")
    print("Дейкстра (h=0), исследовано:",len(ed))

def task3():
    edges=[("A","B",2),("A","C",8),("B","D",5),("C","D",1),("C","E",7),
           ("D","F",3),("E","F",2),("E","G",6),("F","H",4),("G","H",3),("H","T",5)]
    g={v:[] for v in "ABCDEFGHT"}
    for u,v,w in edges: g[u].append((v,w)); g[v].append((u,w))
    h={"A":8,"B":7,"C":6,"D":5,"E":4,"F":3,"G":3,"H":2,"T":0}
    # истинные расстояния до T
    rev={v:[] for v in g}
    for u in g:
        for v,w in g[u]: rev[v].append((u,w))
    true,_,_=dijkstra(rev,"T","T") if False else (None,None,None)
    # Dijkstra от T для всех расстояний
    q=[(0,"T")]; ds={"T":0}
    while q:
        d,u=heapq.heappop(q)
        if d!=ds[u]: continue
        for v,w in g[u]:
            if d+w<ds.get(v,1e9): ds[v]=d+w; heapq.heappush(q,(d+w,v))
    print("Задание 3. Допустимость h:")
    for v in g: print(v,"h=",h[v],"истинное=",ds[v],"допустима=",h[v]<=ds[v])
    p,c,e=astar(g,"A","T",lambda v:h[v]); p0,c0,e0=dijkstra(g,"A","T")
    print("A*:",p,c,"исследовано:",e)
    print("Дейкстра:",p0,c0,"исследовано:",e0)

if __name__=="__main__":
    task1(); print(); task2(); print(); task3()
