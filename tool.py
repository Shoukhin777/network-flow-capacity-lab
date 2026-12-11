# Created and owned by Shoukhin.
"""Exact offline directed maximum-flow and minimum-cut analysis."""
import argparse
from collections import deque
import json

def valid_id(x):
    if not isinstance(x,str) or not x.strip():
        raise ValueError("invalid identifier")
    return x

def solve(nodes,links,source,destination):
    if not isinstance(nodes,list) or not 2<=len(nodes)<=200:
        raise ValueError("invalid node inventory")
    names=[valid_id(x) for x in nodes]
    if len(set(names))!=len(names):raise ValueError("duplicate node")
    source=valid_id(source);destination=valid_id(destination)
    if source==destination or source not in names or destination not in names:
        raise ValueError("distinct known endpoints required")
    if not isinstance(links,list) or len(links)>2000:
        raise ValueError("invalid link inventory")
    graph={x:[] for x in names};edges=[];original=[];seen=set()
    for link in links:
        if not isinstance(link,dict):raise ValueError("invalid link")
        i=valid_id(link.get("id"));a=valid_id(link.get("source"));b=valid_id(link.get("destination"));c=link.get("capacity")
        if i in seen or a==b or a not in graph or b not in graph or type(c) is not int or not 0<=c<=10**15:
            raise ValueError("invalid link")
        seen.add(i);original.append((i,a,b,c))
    # Every input edge has its own residual reverse edge, including parallels.
    for i,a,b,c in sorted(original):
        index=len(edges)
        edges.extend([[a,b,c],[b,a,0]])
        graph[a].append(index);graph[b].append(index+1)
    total=0
    def search():
        reached={source:None};queue=deque([source])
        while queue:
            a=queue.popleft()
            for index in graph[a]:
                _,b,c=edges[index]
                if c>0 and b not in reached:
                    reached[b]=index;queue.append(b)
        return reached
    while True:
        reached=search()
        if destination not in reached:break
        path=[];x=destination
        while x!=source:
            index=reached[x];path.append(index);x=edges[index][0]
        amount=min(edges[index][2] for index in path)
        for index in path:
            edges[index][2]-=amount;edges[index^1][2]+=amount
        total+=amount
    cut=set(reached)
    flows=[];cut_links=[]
    for k,(i,a,b,c) in enumerate(sorted(original)):
        used=c-edges[2*k][2]
        flows.append({"id":i,"source":a,"destination":b,"capacity":c,"flow":used})
        if a in cut and b not in cut:cut_links.append({"id":i,"capacity":c})
    return {"maximum_flow":total,"links":flows,"minimum_cut":{"source_side":sorted(cut),
            "destination_side":sorted(set(names)-cut),"links":cut_links,
            "capacity":sum(x["capacity"] for x in cut_links)}}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:x=json.load(f)
        if not isinstance(x,dict):raise ValueError("object required")
        print(json.dumps(solve(*(x.get(k) for k in ("nodes","links","source","destination"))),indent=2))
    except (OSError,ValueError):p.error("invalid network inventory")
if __name__=="__main__":main()
