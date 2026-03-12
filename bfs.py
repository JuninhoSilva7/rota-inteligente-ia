import networkx as nx


def bfs_route(graph, start, goal):

    path = nx.shortest_path(graph, start, goal)

    return path
