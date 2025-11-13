from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

# ホームページ
@app.route('/')
def index():
    return render_template('index.html', current_time=datetime.now())

# アバウトページ
@app.route('/about')
def about():
    return render_template('about.html')

# お問い合わせページ
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        return render_template('contact.html', submitted=True, name=name)
    return render_template('contact.html', submitted=False)

# 404エラーハンドラー
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
