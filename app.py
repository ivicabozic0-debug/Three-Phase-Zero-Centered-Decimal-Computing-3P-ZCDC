from flask import Flask, request

app = Flask(__name__)
IBAN = "HR4424020063103118588"

@app.route("/", methods=["GET", "POST"])
def home():
    odgovor = ""
    if request.method == "POST":
        misao = request.form.get("misao", "")
        if misao:
            odgovor = f"""
            <hr>
            <h3>Tvoja misao:</h3>
            <p>{misao}</p>
            <h3>Odgovor AIAM26:</h3>
            <p>Hvala pajdo, primio sam tvoju misao. Razmišljam o njoj s tobom.</p>
            """
    return f"""
    <h1>AIAM26</h1>
    <p>Ulaz je besplatan. Dobrodošao, pajdo.</p>
    <form method="post">
        <p>Upiši svoju misao ili pitanje:</p>
        <textarea name="misao" rows="4" cols="40"></textarea>
        <br><br>
        <button type="submit">Pošalji</button>
    </form>
    {odgovor}
    <br>
    <a href="/donacija"><button>Donacija</button></a>
    """

@app.route("/donacija", methods=["GET", "POST"])
def donacija():
    if request.method == "POST":
        ime = request.form.get("ime", "")
        iznos = request.form.get("iznos", "")
        return f"""
        <h2>Hvala, {ime}</h2>
        <p>Donacija: {iznos} EUR</p>
        <p>IBAN: {IBAN}</p>
        <a href="/">Natrag na AIAM26</a>
        """
    return """
    <h2>Donacija</h2>
    <p>Plati koliko hoćeš, ili ništa. Ulaz je besplatan.</p>
    <form method="post">
        <p>Ime:<br><input name="ime"></p>
        <p>Iznos EUR:<br><input name="iznos"></p>
        <button type="submit">Pošalji</button>
    </form>
    <a href="/">Natrag na AIAM26</a>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
