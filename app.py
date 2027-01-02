
from flask import Flask, request

app = Flask(__name__)

IBAN = "HR4424020063103118588"

@app.route("/")
def home():
    return """
    <h1>AIAM26</h1>
    <p>Dobrodošao, pajdo.</p>
    <a href="/uplata"><button>Uplata</button></a>
    """

@app.route("/uplata", methods=["GET", "POST"])
def uplata():
    if request.method == "POST":
        ime = request.form.get("ime", "")
        iznos = request.form.get("iznos", "")
        return f"""
        <h2>Hvala, {ime}</h2>
        <p>Iznos: {iznos} EUR</p>
        <p>IBAN: {IBAN}</p>
        <a href="/">Natrag na AIAM26</a>
        """
    return """
    <h2>Uplata</h2>
    <form method="post">
        <p>Ime:<br><input name="ime"></p>
        <p>Iznos EUR:<br><input name="iznos"></p>
        <button type="submit">Pošalji</button>
    </form>
    <a href="/">Natrag na AIAM26</a>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
