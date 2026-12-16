from pathlib import Path

from flask import Flask, render_template

from data.BlogPostRepository import BlogPostRepository

app = Flask(__name__)
repo = BlogPostRepository(Path(__file__).parent / "posts.json")


@app.route('/')
def index():
    return render_template("index.html", posts=repo.get_all())


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
