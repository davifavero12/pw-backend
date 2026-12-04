from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template(
        "index.html",
        titulo="meu site incrivel",
        mensagem="bem-vindo(a)",
        clima="ensolarado",
        autor="davi" 
    )

if __name__ == "__main__":
    app.run(debug=True)