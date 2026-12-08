"""Рабочая тетрадь №10. Раскраска, клики, независимые множества."""
def greedy(g,order):
    c={}
    for v in order:
        used={c[u] for u in g[v] if u in c};k=0
        while k in used:k+=1
        c[v]=k
    return c
def welsh_powell(g):
    return greedy(g,sorted(g,key=lambda v:(-len(g[v]),v)))
def dsatur(g):
    c={}
    while len(c)<len(g):
        v=max((x for x in g if x not in c),key=lambda x:(len({c[y] for y in g[x] if y in c}),len(g[x]),x))
        used={c[y] for y in g[v] if y in c};k=0
        while k in used:k+=1
        c[v]=k
    return c
def bron_kerbosch(g):
    out=[]
    def bk(R,P,X):
        if not P and not X:out.append(sorted(R));return
        for v in list(P):
            bk(R|{v},P&g[v],X&g[v]);P.remove(v);X.add(v)
    bk(set(),set(g),set())
    return out
def make_graph(v,e):
    g={x:set() for x in v}
    for a,b in e:g[a].add(b);g[b].add(a)
    return g
def complement(g):
    return {v:set(g)-{v}-g[v] for v in g}
def task1():
    v=list("ABCDEFGH")
    e=[("A","B"),("A","C"),("A","D"),("A","E"),("B","C"),("B","F"),("C","D"),("C","F"),("C","G"),
       ("D","E"),("D","G"),("E","H"),("F","G"),("F","H"),("G","H")]
    g=make_graph(v,e)
    for name,c in [("Жадный",greedy(g,v)),("Вельш–Пауэлл",welsh_powell(g)),("DSatur",dsatur(g))]:
        print("Задание 1.",name,c,"число цветов:",len(set(c.values())))
    print("Проверка правильности:",all(c[a]!=c[b] for a,b in e))
def task2():
    v=list("ABCDEFGH")
    e=[("A","B"),("A","C"),("A","D"),("B","C"),("B","D"),("C","D"),("C","E"),
       ("D","F"),("E","F"),("E","G"),("F","G"),("F","H"),("G","H")]
    g=make_graph(v,e);cliques=bron_kerbosch(g);mx=max(map(len,cliques))
    independent=bron_kerbosch(complement(g));mi=max(map(len,independent))
    print("Задание 2. Максимальные клики:",[x for x in cliques if len(x)==mx])
    print("Максимальный размер клики:",mx)
    print("Максимальные независимые множества:",[x for x in independent if len(x)==mi])
    print("Максимальный размер независимого множества:",mi)
def task3():
    v=["M1","M2","M3","P1","P2","P3"]
    e=[("M1","M2"),("M1","M3"),("M1","P1"),("M2","M3"),("M2","P2"),
       ("M3","P1"),("M3","P2"),("M3","P3"),("P1","P2"),("P1","P3"),("P2","P3")]
    g=make_graph(v,e);c=welsh_powell(g)
    slots={}
    for x,k in c.items():slots.setdefault(k,[]).append(x)
    print("Задание 3. Расписание:",slots,"число слотов:",len(slots))
    print("Проверка конфликтов:",all(c[a]!=c[b] for a,b in e))
if __name__=="__main__":
    task1();print();task2();print();task3()
