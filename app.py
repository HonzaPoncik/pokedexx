from flask import Flask, render_template, request, redirect, url_for
import requests

app = Flask(__name__)

# Základní adresa PokéAPI
POKEAPI_URL = "https://pokeapi.co/api/v2/pokemon"


def get_pokemon_list(limit=24, offset=0):
    """Pomocná funkce pro načtení seznamu Pokémonů z API (ve výchozím stavu 24)"""
    try:
        response = requests.get(f"{POKEAPI_URL}?limit={limit}&offset={offset}")
        if response.status_code == 200:
            data = response.json().get('results', [])
            pokemon_list = []
            for p in data:
                # Načteme detail každého Pokémona (pro obrázek a typy)
                detail = get_pokemon_detail(p['name'])
                if detail:
                    pokemon_list.append(detail)
            return pokemon_list
    except Exception as e:
        print(f"Chyba při načítání API: {e}")
    return []


def get_pokemon_detail(name_or_id):
    """Pomocná funkce pro načtení jednoho Pokémona podle jména nebo ID"""
    try:
        response = requests.get(f"{POKEAPI_URL}/{str(name_or_id).lower()}")
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        print(f"Chyba při načítání detailu: {e}")
    return None


# --- ROUTY / ADRESY STRÁNEK ---

@app.route("/")
def index():
    """Hlavní stránka - Zobrazí přesně prvních 24 Pokémonů"""
    pokemons = get_pokemon_list(limit=24, offset=0)
    return render_template("index.html", pokemons=pokemons)


@app.route("/pokemon/<name_or_id>")
def detail(name_or_id):
    """Detail konkrétního Pokémona"""
    pokemon = get_pokemon_detail(name_or_id)
    if not pokemon:
        return redirect(url_for('index'))
    return render_template("detail.html", pokemon=pokemon)


@app.route("/search")
def search():

    query = request.args.get("q", "").strip()
    if query:
        return redirect(url_for("detail", name_or_id=query))
    return redirect(url_for("index"))


@app.route("/about")
def about():
    """Stránka O aplikaci"""
    return render_template("about.html")
@app.route("/admin")
def admin():

    return render_template("admin.html")

from auth import auth_bp

app.register_blueprint(auth_bp)

if __name__ == "__main__":
    # Vývojářský režim v PyCharmu
    app.run(debug=True)



