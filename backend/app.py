from app import create_app
from app.config import Config

app = create_app()

if __name__ == '__main__':
    runtime_config = Config.runtime()
    if runtime_config['PRINT_ROUTES']:
        print("已注册接口列表：")
        for rule in app.url_map.iter_rules():
            print(rule)

    app.run(
        host=runtime_config['HOST'],
        port=runtime_config['PORT'],
        debug=runtime_config['FLASK_DEBUG'],
    )
