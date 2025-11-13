# Flask Webアプリケーション

Pythonの軽量Webフレームワーク「Flask」を使用したWebアプリケーションです。

## 機能

- 🏠 ホームページ：現在時刻を表示し、Flaskの特徴を紹介
- 📖 アバウトページ：アプリケーションと技術スタックの説明
- 📧 お問い合わせページ：フォーム送信機能付き
- 🎨 レスポンシブデザイン：モバイル対応
- ❌ カスタム404エラーページ

## セットアップ方法

### 1. 必要な環境

- Python 3.8以上

### 2. 依存パッケージのインストール

```bash
pip install -r requirements.txt
```

### 3. アプリケーションの起動

```bash
python app.py
```

アプリケーションが起動したら、ブラウザで以下のURLにアクセスしてください：

```
http://localhost:5000
```

## プロジェクト構成

```
.
├── app.py                 # メインアプリケーション
├── requirements.txt       # 依存パッケージリスト
├── templates/            # HTMLテンプレート
│   ├── base.html         # ベーステンプレート
│   ├── index.html        # ホームページ
│   ├── about.html        # アバウトページ
│   ├── contact.html      # お問い合わせページ
│   └── 404.html          # 404エラーページ
└── static/               # 静的ファイル
    └── css/
        └── style.css     # スタイルシート
```

## 使用技術

- **Backend:** Python 3 + Flask 3.0
- **Template Engine:** Jinja2
- **Frontend:** HTML5, CSS3

## ページ一覧

- `/` - ホームページ
- `/about` - アバウトページ
- `/contact` - お問い合わせページ

## 開発モード

`app.py`のデバッグモードが有効になっているため、コードの変更は自動的に反映されます。

本番環境では、`app.run(debug=True)`を`app.run(debug=False)`に変更してください。

## ライセンス

このプロジェクトはMITライセンスの下で公開されています。
