#!/usr/bin/env python3
"""Exact combinatorial replay; no circle solver or floating point."""
from collections import Counter, defaultdict, deque
from itertools import combinations
from random import Random


def edge(x, y):
    return min(x, y), max(x, y)


def crossing(e, f):
    a, b = e
    c, d = f
    return a < c < b < d or c < a < d < b


def augment(n, edges):
    tris = []
    initial = list(range(2*n))
    faces = [initial]
    for i, j in sorted(edges):
        a, b = 2*i, 2*j
        idx = next(k for k, face in enumerate(faces) if a in face and b in face)
        face = faces.pop(idx)
        u, v = face.index(a), face.index(b)
        if u > v:
            u, v = v, u
        left, right = face[u:v+1], face[v:]+face[:u+1]
        assert min(len(left), len(right)) >= 3
        faces.extend((left, right))
    fresh = 2*n
    for ring in faces:
        if len(ring) == 3:
            tris.append(tuple(ring))
        else:
            for a, b in zip(ring, ring[1:]+ring[:1]):
                tris.append((fresh, a, b))
            fresh += 1
    rims = [initial]
    while len(rims[-1]) > 3:
        inner = rims[-1]
        n_out = max(3, (len(inner)+1)//2)
        outer = list(range(fresh, fresh+n_out))
        fresh += n_out
        n_double = len(inner)-n_out
        assert 0 <= n_double <= n_out
        i = 0
        for j, a in enumerate(outer):
            w = 1 + (j < n_double)
            for s in range(w):
                u, v = inner[i+s], inner[(i+s+1) % len(inner)]
                tris.append((a, v, u))
            i += w
            tris.append((a, outer[(j+1) % n_out], inner[i % len(inner)]))
        assert i == len(inner)
        rims.append(outer)
    a, b, c = rims[-1]
    d = fresh
    tris.extend(((d,b,a), (d,c,b), (d,a,c)))
    return tris, rims, (a,b,c,d)


def check(n, edges):
    triangles, rims, (a,b,c,d) = augment(n, edges)
    assert len({tuple(sorted(t)) for t in triangles}) == len(triangles)
    oriented = Counter()
    adj = defaultdict(set)
    links = defaultdict(lambda: defaultdict(set))
    for p,q,r in triangles:
        for i,j,k in ((p,q,r),(q,r,p),(r,p,q)):
            oriented[i,j] += 1
            adj[i].add(j)
            adj[j].add(i)
            links[i][j].add(k)
            links[i][k].add(j)
    assert all(mult == 1 and oriented[j,i] == 1 for (i,j), mult in oriented.items())
    assert len(adj)-len(oriented)//2+len(triangles) == 2
    assert {edge(i//2,j//2) for i in range(0,2*n,2) for j in adj[i]
            if j < 2*n and j%2==0} == set(edges)
    for star in links.values():
        assert all(len(js)==2 for js in star.values())
        start=next(iter(star))
        visited={start}
        todo=[start]
        while todo:
            u=todo.pop()
            for v in star[u]-visited:
                visited.add(v)
                todo.append(v)
        assert len(visited)==len(star)
    sources=set().union(*map(set,rims[1:]))-{a,b,d}
    assert all(len(adj[u])<=7 for u in sources)
    distances={c:0}
    queue=deque([c])
    while queue:
        u=queue.popleft()
        if u in sources:
            for v in adj[u]-distances.keys():
                distances[v]=distances[u]+1
                queue.append(v)
    assert all(distances[v]<=(n-1).bit_length()+3 for v in rims[0])
    assert set().union(*map(set,rims))-{a,b} <= distances.keys()
    return len(triangles)


def main():
    graphs=triangles=0
    rng=Random(120826)
    for n in (4,5):
        edge_set=list(combinations(range(n),2))
        for mask in range(1<<len(edge_set)):
            graph=[e for i,e in enumerate(edge_set) if mask>>i&1]
            if any(crossing(e,f) for e,f in combinations(graph,2)):
                continue
            triangles+=check(n, graph)
            graphs+=1
    for n in (6,7,9,10,16,19,32,63,64,65,125,256,257):
        for _ in range(10):
            candidates=list(combinations(range(n),2))
            rng.shuffle(candidates)
            graph=[]
            for e in candidates:
                if rng.randrange(3)!=0 and all(not crossing(e,f) for f in graph):
                    graph.append(e)
            triangles+=check(n, graph)
            graphs+=1
    print(f"{graphs:,} outerplanar inputs; {triangles:,} oriented triangles checked")


if __name__=="__main__":
    main()
