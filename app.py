from flask import Flask, render_template
app = Flask(__name__)

@app.route("/")
def HTML_barber3():
    return render_template("HTML_barber3.html")

@app.route("/")
def HTML_barber4():
    return render_template("HTML_barber4.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)