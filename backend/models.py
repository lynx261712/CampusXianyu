from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Product(db.Model):
    __tablename__ = 'products'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)  # 商品标题
    price = db.Column(db.Float, nullable=False)  # 价格
    image_url = db.Column(db.String(500))  # 图片链接
    seller_name = db.Column(db.String(50))  # 卖家名字
    seller_avatar = db.Column(db.String(500))  # 卖家头像

    # 状态：0=在售, 1=已卖出
    status = db.Column(db.Integer, default=0)