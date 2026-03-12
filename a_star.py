import networkx as nx


def a_star_route(graph, start, goal):

    path = nx.astar_path(graph, start, goal, weight='weight')

    distance = nx.astar_path_length(graph, start, goal, weight='weight')

    return path, distance
