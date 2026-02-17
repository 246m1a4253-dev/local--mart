from flask import Flask, render_template, request, jsonify
import math

app = Flask(__name__)

# Mock Users
users = {
    "admin": "1234"
}

# Mock Vendors
vendors = [
    {"name": "Fresh Milk", "shop": "Dairy Hub", "lat": 12.9716, "lon": 77.5946, "price": 50, "category": "essentials"},
    {"name": "Organic Vegetables", "shop": "Green Market", "lat": 12.9750, "lon": 77.6000, "price": 120, "category": "essentials"},
    {"name": "Plumbing Service", "shop": "FixIt Pro", "lat": 12.9600, "lon": 77.5900, "price": 500, "category": "services"}
]

def calculate_distance(lat1, lon1, lat2, lon2):
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)

    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    return R * c

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    if users.get(data["username"]) == data["password"]:
        return jsonify({"success": True})
    return jsonify({"success": False})

@app.route("/get-local-items")
def get_local_items():
    user_lat = float(request.args.get("lat"))
    user_lon = float(request.args.get("lon"))
    category = request.args.get("category")

    filtered = [v for v in vendors if v["category"] == category]

    for v in filtered:
        v["distance"] = calculate_distance(user_lat, user_lon, v["lat"], v["lon"])

    filtered.sort(key=lambda x: x["distance"])

    nearest_distance = filtered[0]["distance"] if filtered else None

    for v in filtered:
        v["nearest"] = (v["distance"] == nearest_distance)

    return jsonify(filtered)

if __name__ == "__main__":
    app.run(debug=True)
