
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/sensore", methods=["POST"])
def rilevamento():

    dati = request.json
    distanza = dati["distanza"]

    if distanza < 20:
        stato = "OSTACOLO RILEVATO"
    else:
        stato = "PERCORSO LIBERO"

    print("Distanza ricevuta:", distanza, "cm")
    print("Stato:", stato)

    return jsonify({
        "distanza": distanza,
        "stato": stato
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
