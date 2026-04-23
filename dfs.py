graph={
'A':['B','C','D'],
'B':['E'],
'C':['F'],
'D':['G'],
'E':[],
'F':[],
'G':[]
}

s=['A']
visited=set()

while s:
    node=s.pop()
    if node not in visited:
        print(node,end=' ')
        visited.add(node)

        for i in reversed(graph[node]):
            if i not in visited:
                s.append(i)