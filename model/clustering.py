from sklearn.cluster import KMeans


def cluster_embeddings(embeddings, n_clusters=3):
    model = KMeans(n_clusters=n_clusters)
    labels = model.fit_predict(embeddings)
    return labels