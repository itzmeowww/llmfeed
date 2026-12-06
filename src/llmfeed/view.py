from flask import Flask, flash, g, jsonify, redirect, render_template, request, url_for
from llmfeed.feed import Feed

app = Flask(__name__)


def get_feed():
    if "feed" not in g:
        g.feed = Feed()
    return g.feed

@app.teardown_appcontext
def close_feed(exc):
    feed = g.pop("feed", None)
    if feed is not None:
        feed.close()


from datetime import datetime, timezone

@app.template_filter("datetime")
def format_datetime(value, fmt="%b %d, %Y - %H:%M"):
    dt = datetime.fromisoformat(value).replace(tzinfo=timezone.utc)
    return dt.astimezone().strftime(fmt)

@app.route("/")
def home():
    page = request.args.get("page", 1, type=int)
    size = min(request.args.get("size", 20, type=int), 100)
    posts = get_feed().read_page(page, page_size=size)
    return render_template("index.html", posts=posts, page=page, size=size)

@app.route("/version")
def version():
    return jsonify(latest=get_feed().latest_id())


app.secret_key = "dev"

@app.post("/posts")
def create_post():
    author = request.form.get("author", "").strip()
    content = request.form.get("content", "").strip()

    if not ( author and content):
        flash("All fields are required.")
        return redirect(url_for("home"))

    get_feed().add_post(content, author, reasoning="Posted via web interface")
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
