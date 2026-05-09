from flask import Blueprint, request, redirect
import os
import pandas as pd

upload_bp = Blueprint(
    'upload',
    __name__
)


@upload_bp.route('/upload', methods=['POST'])
def upload():

    file = request.files['file']

    if file:

        path = os.path.join(
            'uploads',
            file.filename
        )

        file.save(path)

        df = pd.read_csv(path)

        df.to_csv(
            'data/content.csv',
            mode='a',
            header=False,
            index=False
        )

    return redirect('/')