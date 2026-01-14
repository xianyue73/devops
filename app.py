from flask import Flask, jsonify
from flask_cors import CORS
from flask_socketio import SocketIO
from config import Config
from api.ci import ci_bp
from api.cd import cd_bp
from api.test import test_bp
from api.monitor import monitor_bp, init_socketio_events
from api.ops import ops_bp
import os

# 创建Flask应用
app = Flask(__name__)
app.config.from_object(Config)

# 启用CORS跨域
CORS(app, resources={r"/api/*": {"origins": "*"}})

# 初始化SocketIO
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

# 注册蓝图
app.register_blueprint(ci_bp, url_prefix='/api/ci')
app.register_blueprint(cd_bp, url_prefix='/api/cd')
app.register_blueprint(test_bp, url_prefix='/api/test')
app.register_blueprint(monitor_bp, url_prefix='/api/monitor')
app.register_blueprint(ops_bp, url_prefix='/api/ops')

# 初始化WebSocket事件
init_socketio_events(socketio)

# 创建必要的目录
os.makedirs(Config.WORKSPACE_DIR, exist_ok=True)
os.makedirs(Config.LOG_DIR, exist_ok=True)

@app.route('/')
def index():
    """首页"""
    return jsonify({
        'name': 'DevOps Platform API',
        'version': '1.0.0',
        'status': 'running'
    })

@app.route('/api/health')
def health_check():
    """健康检查接口"""
    return jsonify({
        'code': 0,
        'msg': 'success',
        'data': {
            'status': 'healthy',
            'timestamp': str(os.times())
        }
    })

@app.errorhandler(404)
def not_found(error):
    """404错误处理"""
    return jsonify({
        'code': 404,
        'msg': 'API endpoint not found'
    }), 404

@app.errorhandler(500)
def internal_error(error):
    """500错误处理"""
    return jsonify({
        'code': 500,
        'msg': 'Internal server error'
    }), 500

if __name__ == '__main__':
    print(f"DevOps Platform API 启动中...")
    print(f"访问地址: http://{Config.HOST}:{Config.PORT}")
    print(f"API文档: http://{Config.HOST}:{Config.PORT}/api")
    
    # 使用SocketIO运行
    socketio.run(
        app,
        host=Config.HOST,
        port=Config.PORT,
        debug=Config.DEBUG,
        allow_unsafe_werkzeug=True
    )

