from flask import Flask, render_template

app = Flask(__name__)

articles = [
    {"id":1,
    "title": "Toast",
    "category": "POS",
    "content" : "This is where information on fixing the issue will be placed"
    },
    {"id":2,
    "title": "Tapin2",
    "category": "POS",
    "content" : "This is where information on fixing the issue will be placed"
    },
    {"id":3,
    "title": "Mashgin",
    "category": "POS",
    "content" : "This is where information on fixing the issue will be placed"
    }
]

@app.route("/")
def home():
    return render_template("index.html", articles=articles)

@app.route("/article/<int:article_id>")
def article_page(article_id):
    for article in articles:
        if article["id"] == article_id:
            return f"<pre>{article['title']}\n\n{article['content']}</pre>"
    return "Article not found"

if __name__ == "__main__":
    app.run(debug=True)

