from flask import Flask, jsonify, request
from flask_cors import CORS 
from bson.objectid import ObjectId
from config import get_db

app = Flask(__name__)
CORS(app)  

db = get_db()
fish_collection = db["fish"]
accessory_collection = db["accessories"]

# -----------------------------
# API - Lấy danh sách cá cảnh
# -----------------------------
@app.route("/api/fish", methods=["GET"])
def get_fish():
    fish_list = []
    for fish in fish_collection.find():
        fish["_id"] = str(fish["_id"])
        fish_list.append(fish)
    return jsonify(fish_list)

# -----------------------------
# API - Lấy danh sách phụ kiện
# -----------------------------
@app.route("/api/accessories", methods=["GET"])
def get_accessories():
    accessories_list = []
    for item in accessory_collection.find():
        item["_id"] = str(item["_id"])
        accessories_list.append(item)
    return jsonify(accessories_list)


# -----------------------------
# API - Thêm cá cảnh
# -----------------------------
@app.route("/api/fish", methods=["POST"])
def add_fish():
    data = request.get_json()
    fish_collection.insert_one(data)
    return jsonify({"message": "Fish added successfully!"})


# -----------------------------
# API - Cập nhật cá cảnh
# -----------------------------
@app.route("/api/fish/<id>", methods=["PUT"])
def update_fish(id):
    data = request.get_json()
    fish_collection.update_one({"_id": ObjectId(id)}, {"$set": data})
    return jsonify({"message": "Fish updated successfully!"})


# -----------------------------
# API - Xóa cá cảnh
# -----------------------------
@app.route("/api/fish/<id>", methods=["DELETE"])
def delete_fish(id):
    fish_collection.delete_one({"_id": ObjectId(id)})
    return jsonify({"message": "Fish deleted successfully!"})


# -----------------------------
# API - Thống kê (aggregation)
# -----------------------------
@app.route("/api/statistics", methods=["GET"])
def statistics():
    pipeline = [
        {"$group": {"_id": "$category", "total": {"$sum": 1}}},
        {"$sort": {"total": -1}}
    ]
    stats = list(fish_collection.aggregate(pipeline))
    return jsonify(stats)

@app.route('/')
def home():
    return "<h2>🐠 Flask Backend đang hoạt động!</h2><p>API có sẵn tại <code>/api/fish</code> và <code>/api/statistics</code></p>"


if __name__ == "__main__":
    app.run(debug=True)
