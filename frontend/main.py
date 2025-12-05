import flet as ft
import requests

# 1. 配置后端地址
API_BASE_URL = "http://127.0.0.1:5000/api"


def main(page: ft.Page):
    # 页面基础设置
    page.title = "校园闲鱼"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window_width = 400
    page.window_height = 800
    page.padding = 0  # 设为0，让导航栏贴底
    page.bgcolor = "#f5f5f5"

    # --- 内容区域 ---
    # 使用 Container 包裹 grid，方便控制边距
    products_grid = ft.GridView(
        expand=True,
        runs_count=2,
        max_extent=200,
        child_aspect_ratio=0.75,
        spacing=10,
        run_spacing=10,
        padding=10
    )

    snack_bar = ft.SnackBar(ft.Text(""))
    page.overlay.append(snack_bar)

    def show_msg(msg, color="red"):
        snack_bar.content.value = msg
        snack_bar.content.color = color
        snack_bar.open = True
        page.update()

    # --- 辅助函数：创建卡片 ---
    def create_product_card(item):
        return ft.Container(
            bgcolor="white",
            border_radius=10,
            padding=0,
            content=ft.Column([
                ft.Image(
                    src=item['image'],
                    width=float("inf"),
                    height=140,
                    fit=ft.ImageFit.COVER,
                    border_radius=ft.border_radius.only(top_left=10, top_right=10)
                ),
                ft.Container(
                    padding=10,
                    content=ft.Column([
                        ft.Text(item['title'], max_lines=2, overflow=ft.TextOverflow.ELLIPSIS, size=14, weight="bold"),
                        # 兼容写法：用 Container 代替 SizedBox
                        ft.Container(height=5),
                        ft.Row([
                            ft.Text(f"¥{item['price']}", color="red", weight="bold", size=16),
                            # 如果 CircleAvatar 也报错，可以删掉这行，或者用 Icon 代替
                            ft.Icon(name="person_pin", color="blue")
                        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
                    ])
                )
            ], spacing=0),
            on_click=lambda e: print(f"点击了商品ID: {item['id']}")
        )

    # --- 核心逻辑：连接后端 ---
    def load_data_from_server():
        products_grid.controls.clear()
        # 兼容写法：用 Container 居中加载条
        products_grid.controls.append(
            ft.Container(
                content=ft.ProgressBar(width=100, color="orange"),
                alignment=ft.alignment.center,
                padding=20
            )
        )
        page.update()

        try:
            res = requests.get(f"{API_BASE_URL}/products")
            if res.status_code == 200:
                json_data = res.json()
                if json_data['code'] == 200:
                    products = json_data['data']
                    products_grid.controls.clear()
                    for p in products:
                        products_grid.controls.append(create_product_card(p))
                    if not products:
                        products_grid.controls.append(ft.Text("暂无商品"))
                else:
                    show_msg(f"服务端错误: {json_data['msg']}")
            else:
                show_msg("网络连接失败，请检查后端")
        except Exception as ex:
            products_grid.controls.clear()
            products_grid.controls.append(ft.Text(f"连接报错: {ex}", color="red"))
            show_msg("无法连接后端")
        page.update()

    # --- 【关键修改】手写底部导航栏 (兼容所有版本) ---

    def switch_tab(e):
        # 获取点击按钮的索引 (0/1/2)
        idx = e.control.data

        # 切换页面内容
        body_content.content = views[idx]

        # 更新按钮颜色（模拟选中状态）
        btn_home.icon_color = "blue" if idx == 0 else "grey"
        btn_add.icon_color = "orange" if idx == 1 else "grey"
        btn_user.icon_color = "blue" if idx == 2 else "grey"

        page.update()

        if idx == 0:
            load_data_from_server()

    # 定义三个简单的图标按钮
    btn_home = ft.IconButton(icon="home", icon_color="blue", data=0, on_click=switch_tab)
    # 中间放个大一点的发布按钮
    btn_add = ft.IconButton(icon="add_circle", icon_color="grey", icon_size=40, data=1, on_click=switch_tab)
    btn_user = ft.IconButton(icon="person", icon_color="grey", data=2, on_click=switch_tab)

    # 手写导航栏容器
    custom_nav = ft.Container(
        bgcolor="white",
        padding=10,
        border=ft.border.only(top=ft.BorderSide(1, "grey")),  # 上边框
        content=ft.Row(
            [btn_home, btn_add, btn_user],
            alignment=ft.MainAxisAlignment.SPACE_AROUND  # 均匀分布
        )
    )

    # 简单的占位页面
    post_view = ft.Container(content=ft.Text("这里是发布页面", size=20), alignment=ft.alignment.center)
    profile_view = ft.Container(content=ft.Text("这里是个人中心", size=20), alignment=ft.alignment.center)

    views = [products_grid, post_view, profile_view]

    # 页面主体容器
    body_content = ft.Container(content=products_grid, expand=True)

    # --- 页面组装 ---
    page.add(
        # 顶部栏
        ft.Container(
            padding=10,
            bgcolor="white",
            content=ft.Row([
                ft.Text("校园集市", size=24, weight="bold", color="black"),
                ft.IconButton(icon="refresh", icon_color="black", on_click=lambda e: load_data_from_server())
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
        ),
        # 中间内容 (自动伸缩)
        body_content,
        # 底部导航
        custom_nav
    )

    # 启动加载
    load_data_from_server()


ft.app(target=main)
