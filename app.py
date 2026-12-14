from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>सरकारी साथी - Sarkari Saathi</h1><p>Namaste, mera pehla project!</p>"

if __name__ == "__main__":
    app.run(debug=True)