import pandas as pd


class AnalyticsEngine:
    def __init__(self):
        self.logs = []

    def log_search(self, query):
        self.logs.append(query)

    def total_searches(self):
        return len(self.logs)

    def export_logs(self):
        df = pd.DataFrame({'queries': self.logs})
        df.to_csv('data/analytics.csv', index=False)