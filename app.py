from flask import Flask, request
import os
from html import escape

app = Flask(__name__)

IME = "Ivica Božić"
IBAN = "HR4424020063103118588"

@app.route("/", methods=["GET", "POST"])
def home():
    rezultat = ""
    if request.method == "POST":
        ime = escape(request.form.get("ime", ""))
        iznos = escape(request.form.get("iznos", ""))
        rezultat = f"""
        <hr>
        <h2>Podaci za uplatu</h2>
        <p><b>Primatelj:</b> {IME}</p>
        <p><b>IBAN:</b> {IBAN}</p>
        <p><b>Iznos:</b> {iznos} EUR</p>
        <p><b>Uplatitelj:</b> {ime}</p>
        <p><b>Svrha:</b> Uplata - {ime}</p>
        """
    return f"""
    <html><body style="font-family:Arial;max-width:500px;margin:40px auto;padding:20px">
    <h1>Uplata</h1>
    <form method="post">
      <p>Ime i prezime:<br><input name="ime" required style="width:100%;padding:10px"></p>
      <p>Iznos (EUR):<br><input name="iznos" type="number" step="0.01" required style="width:100%;padding:10px"></p>
      <button style="padding:12px 20px">Prikaži podatke za uplatu</button>
    </form>
    {rezultat}
    </body></html>
    """

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
