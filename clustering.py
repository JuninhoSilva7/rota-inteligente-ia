import pandas as pd
from sklearn.cluster import KMeans


def cluster_deliveries(path, k=2):

    df = pd.read_csv(path)

    coords = df[['x', 'y']]

    kmeans = KMeans(n_clusters=k)

    df['cluster'] = kmeans.fit_predict(coords)

    return df
