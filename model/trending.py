from collections import Counter


class TrendingEngine:
    def __init__(self):
        self.search_history = []

    def add_query(self, query):
        self.search_history.append(query)

    def get_trending(self, top_n=5):
        counter = Counter(self.search_history)
        return counter.most_common(top_n)