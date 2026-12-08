import os
from contextlib import closing

import pyodbc
from flask import Flask, render_template, request

app = Flask(__name__)

# 連線資訊一律從環境變數讀取，不寫進程式碼（範例見 .env.example）
DB_DRIVER = os.environ.get('DB_DRIVER', 'ODBC Driver 17 for SQL Server')
DB_SERVER = os.environ.get('DB_SERVER', '')
DB_NAME = os.environ.get('DB_NAME', '')
DB_USER = os.environ.get('DB_USER', '')
DB_PASSWORD = os.environ.get('DB_PASSWORD', '')


def get_connection():
    return pyodbc.connect(
        f'DRIVER={DB_DRIVER};SERVER={DB_SERVER};DATABASE={DB_NAME};UID={DB_USER};PWD={DB_PASSWORD}'
    )


@app.route('/', methods=['GET', 'POST'])
def index():
    query_results = []
    show_result_table = False  # 有查詢過才顯示結果表格

    if request.method == 'POST':
        machine_number = request.form.get('machine_number', '')
        model = request.form.get('model', '')
        size = request.form.get('size', '')
        feeder = request.form.get('feeder', '')

        # 以參數化查詢帶入使用者輸入，避免 SQL injection
        query = """
            SELECT Xsom_cust AS 客戶ID, Xsom_bill AS 代理, Xsom_nbr AS 訂單號碼, Xsom_code AS 機號,
                   Xsom_part AS 機台料號, Xsom_cmmt AS 機種, Xsom_inch AS 尺吋, Xsom__chr01 AS 工單ID,
                   Xsom_cust_name AS 客戶Name, Xsom_slspsn AS 業務員, Xsom_acsh_date AS 出貨日期,
                   Xsom_desc1 AS 說明一, xsom_feeder AS 口數
            FROM Xsom_refMC
            WHERE Xsom_code LIKE ? AND Xsom_cmmt LIKE ? AND Xsom_inch LIKE ? AND xsom_feeder LIKE ?
        """
        with closing(get_connection()) as connection:
            cursor = connection.cursor()
            cursor.execute(query, (f'%{machine_number}%', f'%{model}%', f'%{size}%', f'%{feeder}%'))
            query_results = cursor.fetchall()

        show_result_table = True

    return render_template('index.html', query_results=query_results, show_result_table=show_result_table)


@app.route('/component/<machine_number>', methods=['GET', 'POST'])
def component(machine_number):
    bom_rows = []   # 零件包（上階）
    part_rows = []  # 零件包內的料件（下階）

    if request.method == 'POST':
        machine_number = request.form.get('machine_number')

    with closing(get_connection()) as connection:
        cursor = connection.cursor()
        cursor.execute('SELECT * FROM sbom_det WHERE sbom_code = ?', (machine_number,))
        data = cursor.fetchall()

    for row in data:
        if row.sbom_code_par is None:
            bom_rows.append(row)
        else:
            part_rows.append(row)

    return render_template('index2.html', bom_rows=bom_rows, part_rows=part_rows, machine_number=machine_number)


if __name__ == '__main__':
    app.run(debug=os.environ.get('FLASK_DEBUG') == '1')
