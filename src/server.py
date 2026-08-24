from flask import Flask, request

app = Flask(__name__)


def read_html(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read()
        print(f"[OK] Отдаю файл: {filename}")
        return content, 200, {"Content-Type": "text/html; charset=utf-8"}
    except FileNotFoundError:
        error_msg = f"<h1>Ошибка: файл {filename} не найден!</h1>"
        print(f"[ERROR] Файл не найден: {filename}")
        return error_msg, 500


# Основные маршруты (без .html)
@app.route("/")
def index():
    return read_html("index.html")


@app.route("/categories")
def categories():
    return read_html("categories.html")


@app.route("/orders")
def orders():
    return read_html("orders.html")


@app.route("/contacts")
@app.route("/contact", methods=["GET"])
def contacts():
    return read_html("contacts.html")


# Временные маршруты (с .html), чтобы браузер не получал 404.
@app.route("/index.html")
def index_html():
    return read_html("index.html")


@app.route("/categories.html")
def categories_html():
    return read_html("categories.html")


@app.route("/orders.html")
def orders_html():
    return read_html("orders.html")


@app.route("/contacts.html")
@app.route("/contact.html")
def contacts_html():
    return read_html("contacts.html")


@app.route("/contact", methods=["POST"])
def contact_post():
    data = request.form.to_dict()
    print("\n=== POST /contact ===")
    for k, v in data.items():
        print(f"{k}: {v}")
    print("====================\n")
    return "OK", 200, {"Content-Type": "text/plain; charset=utf-8"}


if __name__ == "__main__":
    print("=== ЗАПУСК СЕРВЕРА ===")
    app.run(debug=True, port=5000)
