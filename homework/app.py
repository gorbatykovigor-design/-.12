from flask import Flask, render_template

app = Flask(__name__)

quotes = [
    "Життя — це подорож, а не пункт призначення.",
    "Подорожі роблять людину багатшою.",
    "Світ — це книга, і хто не подорожує, читає лише одну сторінку.",
    "Мрій. Подорожуй. Відкривай.",
    "Кожна подорож починається з першого кроку.",
    "Щастя — це квиток у нову країну."
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/countries")
def countries():
    countries_list = [
        "Японія",
        "Італія",
        "Норвегія",
        "Канада",
        "Швейцарія"
    ]
    return render_template("countries.html", countries=countries_list)

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/quotes")
def quotes_page():
    return render_template("quotes.html", quotes=quotes)

if __name__ == "__main__":
    app.run(debug=True)