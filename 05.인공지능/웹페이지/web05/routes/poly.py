from flask import Blueprint, render_template, request, send_file
from io import BytesIO
import matplotlib.pyplot as plt
bp = Blueprint('poly', __name__, url_prefix='/poly')

def model_poly():
    import pandas as pd
    dataset = pd.read_csv('data/PolynomialRegressionData.csv')
    X = dataset.iloc[:, :-1].values
    y = dataset.iloc[:, -1].values

    from sklearn.preprocessing import PolynomialFeatures
    poly = PolynomialFeatures(degree=2)
    X_poly = poly.fit_transform(X)

    from sklearn.linear_model import LinearRegression
    poly_reg = LinearRegression()
    poly_reg.fit(X_poly, y)
    return poly_reg

@bp.route('/data')
def data():
    import pandas as pd
    model = model_poly()
    df = pd.read_csv('data/다항회귀.csv')
    X = df.iloc[:, 1:].values

    from sklearn.preprocessing import PolynomialFeatures
    poly = PolynomialFeatures(degree=2)
    X_poly = poly.fit_transform(X)
    y_pred = model.predict(X_poly)
    df['예측점수'] = y_pred
    df.rename(columns={'name':'이름', 'hour':'공부시간'}, inplace=True)
    df['예측점수'] = df['예측점수'].apply(lambda x:round(x, 2))
    return df.to_html(classes='table table-striped', index=False)

@bp.route('/predict')
def predict():
    model = model_poly()
    hour = float(request.args['hour'])

    from sklearn.preprocessing import PolynomialFeatures
    poly = PolynomialFeatures(degree=2)
    hour_poly = poly.fit_transform([[hour]])
    pred = model.predict(hour_poly)
    return f'{pred[0]:.2f}'

@bp.route('/graph')
def graph():
    import pandas as pd
    dataset = pd.read_csv('data/PolynomialRegressionData.csv')
    X = dataset.iloc[:, :-1].values
    y = dataset.iloc[:, -1].values
    
    model = model_poly()

    import numpy as np
    X_range = np.arange(np.min(X), np.max(X), 0.1)
    X_range = X_range.reshape(len(X_range), 1)

    from sklearn.preprocessing import PolynomialFeatures
    poly = PolynomialFeatures(degree=2)
    X_poly = poly.fit_transform(X_range)

    plt.figure(figsize=(5, 3))
    plt.scatter(X, y, label='실제점수')
    plt.plot(X_range, model.predict(X_poly), label='예측점수', color='g')
    plt.legend()
    plt.show()

    img = BytesIO()
    plt.savefig(img, format='png', bbox_inches='tight')
    plt.close()
    img.seek(0)
    return send_file(img, mimetype='image/png')

@bp.route('/')
def poly():
    return render_template('index.html', pageName='poly.html', title='다항회귀')
    