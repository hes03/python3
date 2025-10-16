from flask import Blueprint, render_template, request, jsonify
import os
import json
import pandas as pd

main_bp = Blueprint('main', __name__)

@main_bp.route('/autocomplete')
def autocomplete():
    query = request.args.get('q', '').lower().strip()
    if not query:
        return jsonify([])

    df = pd.read_csv('movie/movies.csv')
    df['title_lower'] = df['title'].str.lower().str.strip()
    matches = df[df['title_lower'].str.contains(query)]['title'].tolist()
    return jsonify(matches[:10])

@main_bp.route('/')
def index():
    # 1️⃣ 영화차트 JSON 파일 경로
    json_path = 'C:/python/프로젝트/movie_web/data/movie_overview.json'  

    movies = []
    if os.path.exists(json_path):
        with open(json_path, 'r', encoding='utf-8') as f:
            movies = json.load(f)
        movies = movies[:10]  # 상위 10개만 사용


    # index.html은 공통 레이아웃, home.html은 실제 내용
    return render_template(
        'index.html',
        pageName='home.html',
        title='영화 실시간 차트',
        movies=movies
    )