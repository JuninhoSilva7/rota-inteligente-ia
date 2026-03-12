from graph import load_graph
from a_star import a_star_route
from clustering import cluster_deliveries


def main():

    graph = load_graph('data/grafo.csv')

    path, distance = a_star_route(graph, 'A', 'F')

    print("Melhor rota:", path)
    print("Distância:", distance)

    clusters = cluster_deliveries('data/entregas.csv', 2)

    print("\nClusters de entregas:")
    print(clusters)


if __name__ == "__main__":
    main()
