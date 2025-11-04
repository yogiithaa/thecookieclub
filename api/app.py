from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
feedbacks = []
cart = []

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/menu', methods=["GET", "POST"])
def menu():
    cookies = [
        {"name": "Choco Chunk", "desc": "Classic chocolate chunk cookie", "img": "choco-chunk.jpg"},
        {"name": "Red Velvet", "desc": "Rich red velvet, white chips", "img": "red-velvet.jpg"},
        {"name": "Salted Caramel", "desc": "Golden caramel, a touch of salt", "img": "salted-caramel.jpg"}
    ]
    if request.method == "POST":
        selected = request.form.getlist('cookie')
        cart.extend(selected)
        return redirect(url_for('menu'))
    return render_template("menu.html", cookies=cookies, cart=cart)

@app.route('/feedback', methods=["GET", "POST"])
def feedback():
    global feedbacks
    if request.method == "POST":
        name = request.form["name"]
        message = request.form["message"]
        feedbacks.append({"name": name, "msg": message})
        return redirect(url_for('feedback'))
    return render_template("feedback.html", feedbacks=feedbacks)

if __name__ == "__main__":
    app.run(debug=True)
