from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return "<h1>ola mundo!</h1><p>meu primeiro site com flask</p>"

if __name__ == "__main__":
    app.run(debug=True)