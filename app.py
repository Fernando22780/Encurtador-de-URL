import os
import json
import string
import random
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'url-shortener-secret'

DATA_FILE = 'data/urls.json'

def load_urls():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, 'r') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

def save_urls(urls):
    with open(DATA_FILE, 'w') as f:
        json.dump(urls, f, indent=4)

def generate_short_id(length=6):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        original_url = request.form.get('url')
        custom_id = request.form.get('custom_id')
        
        if not original_url:
            flash('A URL é obrigatória.')
            return redirect(url_for('index'))

        if not original_url.startswith(('http://', 'https://')):
            original_url = 'http://' + original_url

        urls = load_urls()
        
        if custom_id:
            if custom_id in urls:
                flash('Este ID personalizado já está em uso.')
                return redirect(url_for('index'))
            short_id = custom_id
        else:
            short_id = generate_short_id()
            while short_id in urls:
                short_id = generate_short_id()

        urls[short_id] = {
            'original_url': original_url,
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'clicks': 0
        }
        
        save_urls(urls)
        return render_template('index.html', short_url=request.host_url + short_id)

    return render_template('index.html')

@app.route('/<short_id>')
def redirect_to_url(short_id):
    urls = load_urls()
    if short_id in urls:
        urls[short_id]['clicks'] += 1
        save_urls(urls)
        return redirect(urls[short_id]['original_url'])
    
    flash('URL não encontrada.')
    return redirect(url_for('index'))

@app.route('/stats')
def stats():
    urls = load_urls()
    return render_template('stats.html', urls=urls)

if __name__ == '__main__':
    app.run(debug=True)
