from flask import Flask
from routes.main import main_bp
from routes.overview import overview_bp
from routes.soup import soup_bp

app = Flask(__name__, template_folder='temp', static_folder='static')

# Blueprint 등록
app.register_blueprint(main_bp)
app.register_blueprint(overview_bp)
app.register_blueprint(soup_bp)

if __name__ == '__main__':
    app.run(port=5000, debug=True)
