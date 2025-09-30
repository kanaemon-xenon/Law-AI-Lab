# app.py
from flask import Flask, render_template
from config import config
from flask import jsonify
def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    @app.route('/')
    def index():
        return render_template('index.html', title='法的双重本性演示平台', description='技术-法学融合研究项目')
    @app.route('/argument-analysis')
    def argument_analysis():
        return render_template('argument.html', title='论证分析工具')
    @app.route('/dual-nature')
    def dual_nature():
        return render_template('dual_nature.html', title='双重本性可视化')
    @app.route('/api/radbruch', methods=['POST'])
    def radbruch_model():
        from flask import request, jsonify
        data = request.get_json()
        moral = float(data.get('moral', 0.5))
        efficacy = float(data.get('efficacy', 0.5))
        if moral < 0.2:
            validity = 0.0
            reason = "法律因极端不正义而失败 （Radbrutch Formula）"
        else:
            validity = 0.7 * moral + 0.3 * efficacy
            reason = "法律有效性加权计算"
        return jsonify({'validity': validity, 'reason': reason})
    @app.route('/radbruch-demo')
    def radbruch_demo():
        """展示拉德布鲁赫公式模拟器页面"""
        return render_template('radbruch-demo.html')
    @app.route('/api/dual-nature-data')
    def get_dual_nature_data():
        """为双重本性可视化提供模拟数据"""
        sample_data = {
            "real_dimension": {
                "categories": ["立法程序", "社会时效", "司法遵从", "历史背景"],
                "values": [0.9, 0.7, 0.8 ,0.6]
                                             },
            "ideal_dimension": {
                "categories": ["道德正确", "正义性", "合理性", "人权保障"],
                "values": [0.8, 0.9, 0.7, 0.9]
                                            }
        }
        return jsonify(sample_data)
    return app
if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
