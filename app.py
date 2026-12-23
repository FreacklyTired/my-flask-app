from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    message = None
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        age = request.form.get("age", "").strip()

        if not name:
            message = "Заполните поле Имя"
        elif not age:
            message = "Заполните поле Возраст"
        elif not age.isdigit():
            message = "Возраст должен быть числом"
        else:
            message = f"Привет, {name}! Тебе {age} лет."

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)