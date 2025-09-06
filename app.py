import os
import pandas as pd
from flask import send_file
from datetime import datetime
from flask import Flask, send_file, render_template
from flask_bootstrap import Bootstrap
app = Flask(__name__)
bootstrap = Bootstrap(app)
df = pd.read_csv('cases.csv')
df['id'] = range(1, len(df)+1)
@app.route('/chart-image')
def send_chart():
    project_root = os.path.dirname(os.path.abspath(__file__))
    image_path = os.path.join(project_root, 'my_first_chart.png')
    return send_file(image_path, mimetype='image/png')
@app.route('/')
def home():
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return render_template('chart_page.html', current_time=current_time)
@app.route('/case/<int:case_id>')
def case_detail(case_id):
    df = pd.read_csv('cases.csv')
    if 0 <= case_id < len(df):
        case_data = df.iloc[case_id].to_dict()
        return render_template('case_detail.html', case=case_data)
    else:
        return "Case not found", 404
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
