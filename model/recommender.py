import pandas as pd
from model.embedder import generate_embeddings
from model.vector_store import VectorStore


class DiscoveryEngine:
    def __init__(self, csv_path):
        self.df = pd.read_csv(csv_path)

        self.contents = (
            self.df['title'] + ' ' + self.df['description']
        ).tolist()

        self.embeddings = generate_embeddings(self.contents)

        dimension = len(self.embeddings[0])

        self.store = VectorStore(dimension)
        self.store.add_vectors(self.embeddings)

    def recommend(self, query, top_k=5):
        query_embedding = generate_embeddings([query])[0]

        distances, indices = self.store.search(query_embedding, top_k)

        results = []

        for idx in indices:
            results.append({
                'title': self.df.iloc[idx]['title'],
                'description': self.df.iloc[idx]['description'],
                'category': self.df.iloc[idx]['category']
            })

        return results