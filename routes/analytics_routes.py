from flask import Blueprint, render_template
import pandas as pd

analytics_bp = Blueprint(
    'analytics',
    __name__
)


@analytics_bp.route('/analytics')
def analytics():

    try:
        df = pd.read_csv(
            'data/analytics.csv'
        )

        total_searches = len(df)

        recent_queries = (
            df['queries']
            .tail(10)
            .tolist()
        )

    except:
        total_searches = 0
        recent_queries = []

    return render_template(
        'analytics.html',
        total_searches=total_searches,
        recent_queries=recent_queries
    )