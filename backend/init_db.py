import os
from flask import Flask
from models import db, Product

app = Flask(__name__)
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'database.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)


def init_database():
    with app.app_context():
        db.drop_all()
        db.create_all()

        # 这里的图片我用了网上的随机图，你也可以换成本地 assets 路径
        p1 = Product(
            title="罗技 G304 鼠标 (九成新)",
            price=99.0,
            image_url="https://picsum.photos/200/200?1",
            seller_name="张三",
            seller_avatar="https://i.pravatar.cc/150?u=1"
        )
        p2 = Product(
            title="考研英语二真题",
            price=45.0,
            image_url="https://picsum.photos/200/200?2",
            seller_name="学霸李四",
            seller_avatar="https://i.pravatar.cc/150?u=2"
        )
        p3 = Product(
            title="帮取西区快递 (小件)",
            price=2.0,
            image_url="https://picsum.photos/200/200?3",
            seller_name="勤工俭学",
            seller_avatar="https://i.pravatar.cc/150?u=3"
        )

        db.session.add_all([p1, p2, p3])
        db.session.commit()
        print(">>> 闲鱼数据库初始化完成！")


if __name__ == '__main__':
    init_database()