from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


def init_db():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        number1 REAL,
        operator TEXT,
        number2 REAL,
        result REAL
    )
    """)

    conn.commit()
    conn.close()


def save_history(number1, operator, number2, result):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO history (number1, operator, number2, result)
    VALUES (?, ?, ?, ?)
    """, (number1, operator, number2, result))

    conn.commit()
    conn.close()

def get_history():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM history")

    history = cursor.fetchall()

    conn.close()

    return history

def delete_history():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM history")

    conn.commit()
    conn.close()

init_db()


@app.route("/delete", methods=["POST"])
def delete():
    delete_history()

    return redirect("/")


@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        number1 = float(request.form["number1"])
        number2 = float(request.form["number2"])
        operator = request.form["operator"]

        if operator == "+":

            result = number1 + number2
            save_history(number1, operator, number2, result)

        elif operator == "-":

            result = number1 - number2
            save_history(number1, operator, number2, result)

        elif operator == "*":

            result = number1 * number2
            save_history(number1, operator, number2, result)

        elif operator == "/":

            if number2 == 0:
                result = "0で割ることはできません"
                return render_template("index.html", result=result)

            result = number1 / number2
            save_history(number1, operator, number2, result)

    history = get_history()

    return render_template(
        "index.html",
        result=result,
        history=history
    )


if __name__ == "__main__":
    app.run(debug=True)