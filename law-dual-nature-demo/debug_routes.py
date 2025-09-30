from app import create_app
app = create_app()
with app.app_context():
    print("已注册的路由器列表：")
    for rule in app.url_map.iter_rules():
        print(f"{rule.rule} -> {rule.endpoint}")

