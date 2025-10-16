from flask import Blueprint, render_template, request, send_file
from io import BytesIO
import matplotlib.pyplot as plt
bp = Blueprint('multi', __name__, url_prefix='/multi')

#다중선형회귀모델 생성
def model_linear():
    import pandas as pd
    from sklearn.linear_model import LinearRegression
    from sklearn.compose import ColumnTransformer
    from sklearn.preprocessing import OneHotEncoder
    
    dataset = pd.read_csv('data/MultipleLinearRegressionData.csv')
    X = dataset.iloc[:, :-1].values
    y = dataset.iloc[:, -1].values
    ct = ColumnTransformer(
    transformers=[('encoder', OneHotEncoder(drop='first'), [2])],
                    remainder='passthrough')
    X_trans = ct.fit_transform(X)

    reg = LinearRegression()
    reg.fit(X_trans, y)
    return reg

@bp.route('/predict')
def predict():
    hour = float(request.args['hour'])
    place = request.args['place']
    absent = int(request.args['absent'])
    places = {'집':[1, 0], '도서관':[0, 1], '카페':[0, 0]}
    p1 = places.get(place)[0]
    p2 = places.get(place)[1]
    model = model_linear()
    pred = model.predict([[p1, p2, hour, absent]])
    return f'{pred[0]:.2f}'

def place(x0, x1):
    dict = {'10':'집', '01':'도서관', '00':'카페'}
    x0 = int(x0)
    x1 = int(x1)
    x = f'{x0}{x1}'
    return dict[x]
@bp.route('/graph')
def graph():
    import pandas as pd
    dataset = pd.read_csv('data/MultipleLinearRegressionData.csv')
    X = dataset.iloc[:, :-1].values
    y = dataset.iloc[:, -1].values
    from sklearn.compose import ColumnTransformer
    from sklearn.preprocessing import OneHotEncoder

    ct = ColumnTransformer(
        transformers=[('encoder', OneHotEncoder(drop='first'), [2])],
        remainder='passthrough'
    )
    X_trans = ct.fit_transform(X)

    reg = model_linear()
    x = [idx for idx, x in enumerate(X_trans)]
    
    
    plt.figure(figsize=(10, 3))
    plt.plot(x, y, marker='o', label='실제점수', ms=8, color='skyblue', lw=2, mec='white')
    plt.plot(x, reg.predict(X_trans), label='예측점수', ls='--', marker='s', ms=4, lw=1.5, color='orange')
    plt.legend()
    xticks = [f'{place(x[0], x[1])}, (시간:{x[2]}, 결석:{x[3]})' for x in X_trans]
    plt.xticks(x, xticks, size=8, rotation=60)
    plt.grid(True, ls='--')
    
    img = BytesIO()
    plt.savefig(img, format='png', bbox_inches='tight')
    plt.close()
    img.seek(0)
    return send_file(img, mimetype='image/png')

#다중선형회귀
@bp.route('/')
def multi():
    return render_template('index.html', pageName='multi.html', title='다중선형회귀')
