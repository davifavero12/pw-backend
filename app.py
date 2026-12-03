from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
    <h1>exemplos de rotas dinamicas</h1>
    <ul>
        <li><a href="/aluno/maria">testar / aluno/maria</a></li>
        <li><a href="/aluno/joao">testar /aluno/joao</a></li>
        <li><a href="/idade/ana/16">testar /idade/ana/16</a></li>
        <li><a href="/idade/carlos/20">testar /idade/carlos/20</a></li>
    </ul>
"""

@app.route("/aluno/<nome>")
def aluno(nome):
    return f"<h1>bem-vindo, {nome}!</h1>"

@app.route("/idade/<nome>/<int:idade>")
def ver_idade(nome, idade):
    if idade >= 18:
        status = "maior de idade"
    else:
        status = "menor de idade"
    return f"<h1>{nome} tem {idade} anos ({status})</h1>"

if __name__ == "__main__":
    app.run(debug=True)