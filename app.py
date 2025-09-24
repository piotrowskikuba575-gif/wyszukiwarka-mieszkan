from flask import Flask, jsonify
from flask_cors import CORS
# Importujemy funkcję ze scrapera
from scraper import fetch_housing_platforms

app = Flask(__name__)
CORS(app)

# --- PRZYKŁADOWE DANE OFERT (MOCK DATA) ---
mockData = [
    { 'id': 1, 'address': 'Karel Doormanstraat, Centrum', 'price': 1450, 'size': 75, 'rooms': 2, 'imageUrl': 'https://placehold.co/400x300/E2E8F0/333?text=Mieszkanie+1' },
    { 'id': 2, 'address': 'Nieuwe Binnenweg, Delfshaven', 'price': 1100, 'size': 55, 'rooms': 1, 'imageUrl': 'https://placehold.co/400x300/D1D5DB/333?text=Mieszkanie+2' },
    { 'id': 3, 'address': 'Kop van Zuid-Entrepot, Feijenoord', 'price': 1800, 'size': 110, 'rooms': 3, 'imageUrl': 'https://placehold.co/400x300/BEE3F8/333?text=Mieszkanie+3' },
    { 'id': 4, 'address': 'Straatweg, Hillegersberg-Schiebroek', 'price': 2200, 'size': 140, 'rooms': 4, 'imageUrl': 'https://placehold.co/400x300/C6F6D5/333?text=Mieszkanie+4' },
    { 'id': 5, 'address': 'Goudsesingel, Kralingen-Crooswijk', 'price': 1300, 'size': 65, 'rooms': 2, 'imageUrl': 'https://placehold.co/400x300/FED7D7/333?text=Mieszkanie+5' },
]

# --- ENDPOINTY API ---

# Endpoint zwracający przykładowe oferty
@app.route("/api/listings")
def get_listings():
    return jsonify(mockData)

# Endpoint zwracający listę platform ze scrapera
@app.route("/api/platforms")
def get_platforms():
    platforms = fetch_housing_platforms()
    return jsonify(platforms)

# --- URUCHOMIENIE SERWERA ---
if __name__ == "__main__":
    app.run(debug=True)

