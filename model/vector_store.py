import faiss
import numpy as np


class VectorStore:
    def __init__(self, dimension):
        self.index = faiss.IndexFlatL2(dimension)

    def add_vectors(self, vectors):
        self.index.add(np.array(vectors).astype('float32'))

    def search(self, query_vector, top_k=5):
        distances, indices = self.index.search(
            np.array([query_vector]).astype('float32'),
            top_k
        )

        return distances[0], indices[0]