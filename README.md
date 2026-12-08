# 機台零件包查詢系統 MachineComponentQuery

> The first version of a parts-lookup tool I built at Pai Lung Machinery (2023): search shipped machines by number, model, size or feeder count, then open each machine's spare-part kits.

我在佰龍機械（2023）做的第一版零件查詢工具，給公司內部同仁使用。後來擴充成給代理商用的 [ComponentQueryBill](https://github.com/zaq1013/ComponentQueryBill)，加上登入、購物車與詢價流程。

## 功能

- **訂單查詢**：用機號、機種、尺吋、口數任意組合搜尋已出貨的機台，結果可點欄位排序。
- **零件包明細**：點選機台後，列出它的零件包，以及每個零件包內的料件與數量。

## 架構

- 後端：Python、Flask、pyodbc
- 前端：Jinja2 模板、jQuery
- 資料庫：Microsoft SQL Server（訂單資料表 `Xsom_refMC`、零件包資料表 `sbom_det`）

零件包資料由 [ComponentDataAnalysis](https://github.com/zaq1013/ComponentDataAnalysis) 依規則自動產生，再寫回 `sbom_det`。

## 本機執行

```bash
pip install -r requirements.txt
cp .env.example .env   # 填入自己的資料庫連線資訊
python app.py
```

## 關於這個 repo

- 這是作品展示用的版本。資料庫連線資訊已從**所有歷史紀錄**中移除，改成從環境變數讀取。
- 查詢已改成參數化，避免 SQL injection。
- repo 不含任何公司資料。
