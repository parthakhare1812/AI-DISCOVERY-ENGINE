from flask import Blueprint, render_template, request
from model.recommender import DiscoveryEngine
from model.ranking import rank_results

recommendation_bp = Blueprint(
    'recommendation',
    __name__
)

engine = DiscoveryEngine('data/content.csv')


@recommendation_bp.route('/', methods=['GET', 'POST'])
def home():

    recommendations = []
    query = ""

    if request.method == 'POST':

        query = request.form['query']

        recommendations = engine.recommend(query)

        recommendations = rank_results(
            recommendations
        )

    return render_template(
        'dashboard.html',
        recommendations=recommendations,
        query=query
    )