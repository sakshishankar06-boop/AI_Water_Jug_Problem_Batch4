from flask import Flask, render_template, request
from water_jug import water_jug_bfs

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/solve", methods=["POST"])
def solve():
    try:
        jug1 = int(request.form["jug1"])
        jug2 = int(request.form["jug2"])
        target = int(request.form["target"])

        if jug1 <= 0 or jug2 <= 0 or target <= 0:
            return render_template(
                "index.html",
                error="Please enter positive numbers."
            )

        if target > max(jug1, jug2):
            return render_template(
                "index.html",
                error="Target must not exceed either jug capacity."
            )

        result = water_jug_bfs(jug1, jug2, target)

        if result:
            return render_template("index.html", result=result)
        else:
            return render_template(
                "index.html",
                error="No solution is possible for these capacities."
            )

    except ValueError:
        return render_template(
            "index.html",
            error="Please enter valid numbers."
        )

if __name__ == "__main__":
    app.run(debug=True)