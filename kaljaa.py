from flask import Flask
import subprocess
import os

app = Flask(__name__)

@app.route("/")
def index():
    # Pääsivu, jossa linkki alert-sivulle
    return '''
        <h1>ilmaista kaljaa</h1>
        <a href="/alert">Klikkaa tästä</a>
    '''

@app.route("/alert")
def alert():
    # Alert-sivu, jossa teksti ja linkki mahdolliseen palautukseen
    return '''
        <h2>kovalevysi on kryptattu</h2>
        <p><a href="/palauta">Paina tästä, jos haluat palauttaa kovalevysi</a></p>
    '''

@app.route("/palauta")
def palauta():
    # Tämä voisi käynnistää palautusprosessin
    print("yes")
    home_dir = os.path.expanduser("~")
    html_file = os.path.join(home_dir, "battery_report2.html")

    # Suoritetaan powercfg-komento
    #subprocess.run(["dir"],check=True)
    #subprocess.run(["mkdir haitta"],check=True)
    #subprocess.run(["type nul > haitta.txt"],check=True)
    subprocess.run(["powercfg",
        "/batteryreport",
        "/output",
        html_file
    ], check=True)
    return "Palautusprosessi valmis"

if __name__ == "__main__":
    app.run(debug=True)
