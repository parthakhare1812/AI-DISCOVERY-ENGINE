def rank_results(results):
    ranked = sorted(
        results,
        key=lambda x: len(x['description']),
        reverse=True
    )

    return ranked