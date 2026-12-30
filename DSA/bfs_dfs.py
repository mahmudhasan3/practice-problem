# from collections import deque
# graph = {
#     "A": ["B", "C"],
#     "B": ["D", "E"],
#     "C": ["I"],
#     "D": ["G"],
#     "E": [],
#     "I": [],
#     "G": []
# }

# def bfs(graph, start):
#     queue = deque([start])
#     visited = {start}

#     while queue:
#         node = queue.popleft()
#         print(node, end= " ")

#         for i in graph[node]:
#             if i not in visited:
#                 visited.add(i)
#                 queue.append(i)

# bfs(graph,start="A")

# # from collections import deque

# # graph = {
# #     "A": ["B", "C"],
# #     "B": ["E","F"],
# #     "C": ["G"],
# #     "E": [],
# #     "F": [],
# #     "G": []
# # }

# # def bfs(graph, start):
# #     queue = deque([start])
# #     visited = {start}

# #     while queue:
# #         node = queue.popleft()
# #         print(node)

# #         for i in graph[node]:
# #             if visited not in queue:
# #                 visited.add(i)
# #                 queue.append(i)

# # bfs(graph, "A")


# # graph = {
# #     "A": ["B", "C"],
# #     "B": ["E","F"],
# #     "C": ["G"],
# #     "E": [],
# #     "F": [],
# #     "G": []
# # }

# # visited = []

# # def dfs(graph, node, visited):
# #     if node not in visited:
# #         print(node)
# #         visited.append(node)

# #         for i in graph[node]:
# #             dfs(graph, i, visited)
# # dfs(graph, "A", visited)


# # graph = {
# #     "A": ["B", "C"],
# #     "B": ["D", "E"],
# #     "C": ["F"],
# #     "D": [],
# #     "E": [],
# #     "F": []
# # }

# # visited = []
# # def dfs(graph, node, visited):
# #     if node not in visited:
# #         visited.append(node)
# #         print(node)

# #         for i in graph[node]:
# #             dfs(graph, i, visited)

# # dfs(graph, "A", visited)

# from collections import deque

# graph = {
#     "A": ["B", "C"],
#     "B": ["D", "E"],
#     "C": ["F"],
#     "D": [],
#     "E": [],
#     "F": []
# }

# def bfs(graph, start):
#     queue = deque([start])
#     visited = {start}

#     while queue:
#         node = queue.popleft()
#         print(node)

#         for i in graph[node]:
#             if node not in visited:
#                 visited.add(i)
#                 queue.append(i)

# bfs(graph, "A")



