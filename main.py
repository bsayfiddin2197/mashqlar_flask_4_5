from flask import Flask


app = Flask(__name__)


@app.route("/")
def shoe_name():
    return f"ismim"

@app.route("/age")
def show_age():
    return f"yoshim 25 da"

@app.route("/city")
def show_city():
    return f"Toshkentda yashayman"

if __name__ == "__main__":
    app.run(debug=True)
