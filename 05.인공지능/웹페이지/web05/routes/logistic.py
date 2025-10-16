from flask import Blueprint, render_template, request, send_file
import matplotlib.pyplot as plt
import numpy as np
from io import BytesIO

bp = Blueprint('logistic', __name__, url_prefix='/logistic')

def model_logistic():
    import pandas as pd
    dataset = pd.read_csv('data/LogisticRegressionData.csv')
    X = dataset.iloc[:, :-1].values
    y = dataset.iloc[:, -1].values

    from sklearn.linear_model import LogisticRegression
    logistic = LogisticRegression()
    logistic.fit(X, y)
    return logistic

@bp.route('/predict')
def predict():
    hour = float(request.args['hour'])
    model = model_logistic()
    pred = model.predict([[hour]])
    pred_proba = model.predict_proba([[hour]])
    data = {'result':int(pred[0]), 
            'fail':f'{pred_proba[0][0]*100:.2f}%', 
            'pass':f'{pred_proba[0][1]*100:.2f}%'}
    return data

@bp.route('/predict/graph')
def predict_graph():
    import pandas as pd
    dataset = pd.read_csv('data/LogisticRegressionData.csv')
    x = dataset.iloc[:, 0].values
    X = x.reshape(len(x), 1)
    y = dataset.iloc[:, 1].values
    
    logistic = model_logistic()

    plt.figure(figsize=(10, 5))
    plt.scatter(X, y, label='real', s=5)
    x_range = np.arange(0, 10.1, 0.1)
    y1 = logistic.coef_ * x_range + logistic.intercept_
    p = 1 / (1+np.exp(-y1))
    y_range = p.reshape(p.shape[1])
        
    plt.plot(x_range, y_range, color='g', label='predict')
    plt.plot(x_range, np.full(len(x_range), 0.5), color='r', ls='--', lw=1)
    yticks = [y for y in np.arange(0, 1.1, 0.5)]
    plt.yticks(yticks, ['Fail', '', 'Pass'])
    xticks = [x for x in np.arange(0, 10.1, 0.1)]
    xlabel = [x if x%0.5==0 else '' for x in xticks]
    plt.xticks(xticks, labels=xlabel, rotation=60, size=8)
    plt.grid(True, ls='--', lw=0.5)
    plt.legend()

    img = BytesIO()
    plt.savefig(img, format='png', bbox_inches='tight')
    plt.close()
    img.seek(0)
    return send_file(img, mimetype='image/png')

@bp.route('/predict/data')
def predict_data():
    import pandas as pd
    df = pd.read_csv('data/로지스틱회귀.csv')
    logistic = model_logistic()

    X = df.loc[:, '공부시간'].values
    X2 = X.reshape(len(X), 1)
    X2.shape
    y_pred = logistic.predict(X2)
    df['pass'] = y_pred
    df['합격예상'] = df['pass'].apply(lambda x:'합격' if x==1 else '불합격')

    y_pred_proba = logistic.predict_proba(X2)
    y_pred_pass = [f'{y[1]*100:.2f}%' for y in y_pred_proba]
    df['예상합격률'] = y_pred_pass
    df.drop(columns='pass', inplace=True)
    return df.to_html(classes='table table-striped table-hover', index=False)

@bp.route('/')
def logistic():
    import pandas as pd
    df = pd.read_csv('data/로지스틱회귀.csv')
    table = df.to_html(classes='table table-striped table-hover', index=False)
    return render_template('index.html', pageName='logistic.html', 
                           title='로지스틱회귀', table=table)
