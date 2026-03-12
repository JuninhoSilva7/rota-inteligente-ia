import pandas as pd
import networkx as nx


def load_graph(path):

    df = pd.read_csv(path)

    G = nx.Graph()

    for _, row in df.iterrows():

        origem = row['origem']
        destino = row['destino']
        distancia = row['distancia']

        G.add_edge(origem, destino, weight=distancia)

    return G
