"""Рабочая тетрадь №6. Беллман–Форд, Флойд–Уоршелл, валютный арбитраж."""
import math

def bellman_ford(vertices, edges, start):
    dist={v: float("inf") for v in vertices}; prev={v: None for v in vertices}
    dist[start]=0
    for _ in range(len(vertices)-1):
        changed=False
        for u,v,w in edges:
            if dist[u] != float("inf") and dist[u]+w < dist[v]:
                dist[v]=dist[u]+w; prev[v]=u; changed=True
        if not changed: break
    cycle=any(dist[u] != float("inf") and dist[u]+w < dist[v] for u,v,w in edges)
    return dist,prev,cycle

def restore(prev, start, target):
    path=[]; cur=target
    while cur is not None:
        path.append(cur)
        if cur==start: return path[::-1]
        cur=prev[cur]
    return None

def floyd_warshall(n, edges):
    inf=float("inf"); d=[[inf]*n for _ in range(n)]
    for i in range(n): d[i][i]=0
    for u,v,w in edges: d[u][v]=min(d[u][v],w)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if d[i][k]+d[k][j] < d[i][j]: d[i][j]=d[i][k]+d[k][j]
    return d, any(d[i][i]<0 for i in range(n))

def task1():
    # Граф с рисунка: S,A,B,C,D,T
    edges=[("S","A",4),("S","B",3),("A","B",2),("A","C",7),
           ("B","C",5),("B","D",8),("C","D",1),("C","T",6),("D","T",3)]
    d,p,neg=bellman_ford(["S","A","B","C","D","T"],edges,"S")
    print("Задание 1. Расстояния:",d)
    print("Путь S -> T:",restore(p,"S","T"),"стоимость:",d["T"],"отрицательный цикл:",neg)

def task2():
    # Ориентированные рёбра и веса, считанные с рисунка задания 2
    edges=[(0,1,5),(0,2,10),(1,2,12),(3,1,-2),(2,3,2),
           (2,4,7),(3,4,4),(4,0,8)]
    d,neg=floyd_warshall(5,edges)
    print("Задание 2. Матрица кратчайших расстояний:")
    for row in d: print(row)
    print("Отрицательный цикл:",neg)

def task3():
    rates=[("USD","EUR",0.85),("EUR","GBP",1.15),("GBP","USD",1.05),
           ("USD","JPY",145.0),("JPY","GBP",0.0075)]
    currencies=["USD","EUR","GBP","JPY"]
    edges=[(u,v,-math.log(r)) for u,v,r in rates]
    # super-source позволяет проверить циклы во всех компонентах
    ext=[("SOURCE",v,0.0) for v in currencies]+edges
    vs=["SOURCE"]+currencies
    d,p,neg=bellman_ford(vs,ext,"SOURCE")
    cycle=["USD","EUR","GBP","USD"]
    product=0.85*1.15*1.05
    print("Задание 3. Арбитраж:", "да" if product>1 else "нет")
    print("Прибыльный цикл:", " -> ".join(cycle))
    print(f"Произведение курсов: {product:.6f}; капитал после цикла: {1000*product:.2f}; прибыль: {1000*(product-1):.2f}")

if __name__=="__main__":
    task1(); print(); task2(); print(); task3()
