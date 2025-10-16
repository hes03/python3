from flask import Blueprint, render_template, request, send_file
from sklearn.linear_model import LinearRegression, SGDRegressor
import pandas as pd
from io import BytesIO
import matplotlib.pyplot as plt
plt.rc('font', family='Malgun Gothic')
plt.rc('axes', unicode_minus=False)
plt.switch_backend('agg')

bp = Blueprint('linear', __name__, url_prefix='/linear')

def model_reg():
    dataset = pd.read_csv('data/LinearRegressionData.csv')
    X = dataset.iloc[:, :-1].values
    y = dataset.iloc[:, -1].values
    reg = LinearRegression()
    reg.fit(X, y)
    return reg


@bp.route('/reg/predict')
def reg_predict():
    reg = model_reg()
    hour = float(request.args['hour'])
    pred = reg.predict([[hour]])
    return f'{pred[0]:.2f}'

@bp.route('/reg/graph')
def reg_graph():
    dataset = pd.read_csv('data/LinearRegressionData.csv')
    X = dataset.iloc[:, :-1].values
    y = dataset.iloc[:, -1].values

    reg = model_reg()

    plt.scatter(X, y, label='실제점수')
    plt.plot(X, reg.predict(X), label='예측점수', color='green')
    plt.grid(True, ls='--', lw=0.5)
    plt.legend()
    plt.xlabel('공부시간')
    plt.ylabel('시험점수')
    
    img = BytesIO()
    plt.savefig(img, format='png')
    plt.close()
    img.seek(0)
    return send_file(img, mimetype='image/png')

def model_sgd():
    dataset = pd.read_csv('data/LinearRegressionData.csv')
    X = dataset.iloc[:, :-1].values
    y = dataset.iloc[:, -1].values
    sgd = SGDRegressor()
    sgd.fit(X, y)
    return sgd


@bp.route('/sgd/predict')
def sgd_predict():
    sgd = model_sgd()
    hour = float(request.args['hour'])
    pred = sgd.predict([[hour]])
    return f'{pred[0]:.2f}'

@bp.route('/sgd/graph')
def graph_sgd():
    dataset = pd.read_csv('data/LinearRegressionData.csv')
    X = dataset.iloc[:, :-1].values
    y = dataset.iloc[:, -1].values

    sgd = model_sgd()

    plt.scatter(X, y, label='실제점수')
    plt.plot(X, sgd.predict(X), label='예측점수', color='green')
    plt.grid(True, ls='--', lw=0.5)
    plt.legend()
    plt.xlabel('공부시간')
    plt.ylabel('시험점수')
    
    img = BytesIO()
    plt.savefig(img, format='png')
    plt.close()
    img.seek(0)
    return send_file(img, mimetype='image/png')

#최소제곱법 페이지 출력
@bp.route('/reg')
def reg():
    return render_template('index.html', pageName='reg.html', title='최소제곱법(선형회귀)')

#경사하강법 페이지 출력
@bp.route('/sgd')
def sgd():
    return render_template('index.html', pageName='sgd.html', title='경사하강법(선형회귀)')