"""Рабочая тетрадь №8. Минимальные остовные деревья."""
import heapq
class DSU:
    def __init__(self,n): self.p=list(range(n)); self.r=[0]*n
    def find(self,x):
        if self.p[x]!=x: self.p[x]=self.find(self.p[x])
        return self.p[x]
    def union(self,a,b):
        a,b=self.find(a),self.find(b)
        if a==b:return False
        if self.r[a]<self.r[b]: a,b=b,a
        self.p[b]=a
        if self.r[a]==self.r[b]: self.r[a]+=1
        return True
def kruskal(vertices,edges):
    idx={v:i for i,v in enumerate(vertices)}; d=DSU(len(vertices)); chosen=[]; total=0
    for u,v,w in sorted(edges,key=lambda x:x[2]):
        if d.union(idx[u],idx[v]): chosen.append((u,v,w)); total+=w
    return chosen,total
def prim(vertices,edges,start):
    g={v:[] for v in vertices}
    for u,v,w in edges:g[u].append((w,v));g[v].append((w,u))
    seen={start}; q=[(w,start,v) for w,v in g[start]]; heapq.heapify(q); out=[]; total=0
    while q and len(seen)<len(vertices):
        w,u,v=heapq.heappop(q)
        if v in seen:continue
        seen.add(v);out.append((u,v,w));total+=w
        for ww,x in g[v]:
            if x not in seen:heapq.heappush(q,(ww,v,x))
    return out,total
def show(title,vertices,edges):
    k,kw=kruskal(vertices,edges);p,pw=prim(vertices,edges,vertices[0])
    print(title);print("Краскал:",k,"вес:",kw);print("Прим:",p,"вес:",pw)
    return k,kw
def task1():
    v=list("ABCDEFGH")
    e=[("A","B",6),("A","D",8),("A","C",4),("B","C",2),("B","E",7),("B","F",5),
       ("C","D",3),("D","E",5),("D","F",5),("D","G",6),("E","F",4),("E","H",3),
       ("F","G",2),("F","H",8),("G","H",5)]
    show("Задание 1. MST графа A-H",v,e)
def task2():
    v=["СПб","Москва","Нижний Новгород","Казань","Уфа","Самара","Екатеринбург","Тюмень","Ростов","Волгоград","Краснодар"]
    e=[("СПб","Нижний Новгород",1200),("СПб","Москва",650),("Москва","Нижний Новгород",400),
       ("Москва","Казань",800),("Нижний Новгород","Казань",400),("Казань","Уфа",500),
       ("Казань","Самара",450),("Уфа","Самара",450),("Уфа","Екатеринбург",550),
       ("Екатеринбург","Тюмень",350),("Самара","Волгоград",850),("Ростов","Волгоград",400),
       ("Ростов","Самара",900),("Москва","Ростов",1100),("Ростов","Краснодар",250)]
    k,w=show("Задание 2. Железнодорожная сеть",v,e)
    deg={x:0 for x in v}
    for a,b,_ in k:deg[a]+=1;deg[b]+=1
    print("Степени в MST:",deg)
    e2=e+[("Москва","Казань",500)]
    k2,w2=kruskal(v,e2);print("После добавления дороги Москва-Казань 500:",k2,"вес:",w2)
def task3():
    v=list("12345678")
    e=[("1","2",7),("1","3",4),("1","4",9),("2","3",6),("2","5",3),("2","6",2),
       ("3","4",5),("3","5",2),("4","6",7),("4","7",5),("5","6",4),("5","8",6),
       ("6","7",3),("6","8",2),("7","8",5)]
    show("Задание 3. Электрическая сеть",v,e)
    print("Оценка операций: Краскал O(E log E), Прим O(E log V); E=15, V=8.")
if __name__=="__main__":
    task1();print();task2();print();task3()
