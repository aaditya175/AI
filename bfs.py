graph={
'A':['B','C'],
'B':['D','E'],
'C':[],
'D':[],
'E':[],
}

q=['A']
visited=set()

while q:
    node=q.pop(0)

    if node not in visited:
        print(node, end= ' ')
        visited.add(node)

        for i in graph[node]:
            if i not in visited:
                q.append(i)