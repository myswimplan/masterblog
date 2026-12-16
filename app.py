"""Flask blog application: list posts and add new ones."""

from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for

from data.PostRepository import PostRepository

app = Flask(__name__)
# Path relative to this file, so the app finds it from any folder.
repo = PostRepository(Path(__file__).parent / "posts.json")


@app.route('/')
def index():
    """Show all blog posts on the home page."""
    return render_template("index.html", posts=repo.get_all())


@app.route('/add', methods=['GET', 'POST'])
def add():
    """Show the form (GET) or save a new post (POST).

    After saving, the user is redirected to the home page.
    """
    if request.method == 'POST':
        repo.add(
            author=request.form.get("author", ""),
            title=request.form.get("title", ""),
            content=request.form.get("content", ""),
        )
        # Redirect after POST so a reload does not send the form twice.
        return redirect(url_for('index'))

    return render_template('add.html')

@app.route('/update/<int:post_id>', methods=['GET', 'POST'])
def update(post_id):
    """Show the edit form (GET) or save the changes (POST)."""
    post = repo.get_by_id(post_id)
    if post is None:
        return "Post not found", 404

    if request.method == 'POST':
        repo.update(
            post_id,
            author=request.form.get("author", ""),
            title=request.form.get("title", ""),
            content=request.form.get("content", ""),
        )
        return redirect(url_for('index'))

    return render_template('update.html', post=post)

@app.route('/delete/<int:post_id>')
def delete(post_id):
    """Delete the post with the given ID, then show the home page."""
    # An unknown ID (e.g. after a page reload) is ignored on purpose.
    repo.delete(post_id)
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)