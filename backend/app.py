import os
from flask import Flask, jsonify
from flask_cors import CORS
from models import db, Product

app = Flask(__name__)
app.json.ensure_ascii = False
CORS(app)

basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'database.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)


# --- 核心接口：获取商品列表 ---
@app.route('/api/products', methods=['GET'])
def get_products():
    # 查询所有“在售”商品
    products = Product.query.filter_by(status=0).all()

    data = []
    for p in products:
        data.append({
            "id": p.id,
            "title": p.title,
            "price": p.price,
            "image": p.image_url,
            "avatar": p.seller_avatar
        })

    return jsonify({"code": 200, "data": data})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)