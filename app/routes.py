from flask import Blueprint, render_template, request
from .main import comparador

main_bp = Blueprint('main_bp', __name__)

# Página inicial
@main_bp.route("/")
def home():
    return render_template("index.html")

# Página do formulário
@main_bp.route("/form", methods=["GET", "POST"])
def formulario():
    resultado = None

    if request.method == "POST":
        palavra1 = request.form.get("palavra1")
        palavra2 = request.form.get("palavra2")

        resultado = comparador(palavra1, palavra2)

    return render_template("form.html", resultado=resultado)
