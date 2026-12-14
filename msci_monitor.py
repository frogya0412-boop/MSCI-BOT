name: MSCI 13:15 Tactical Alert

on:
  schedule:
    # 台灣時間 13:15 = UTC 05:15 (週一至週五)
    - cron: '15 5 * * 1-5'
  workflow_dispatch: # 允許隨時在網頁手動點擊測試執行

jobs:
  run-script:
    runs-on: ubuntu-latest
    steps:
      - name: 取得最新程式碼
        uses: actions/checkout@v4

      - name: 安裝 Python 環境
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: 安裝套件
        run: pip install requests

      - name: 執行 13:15 篩選與推播
        env:
          LINE_NOTIFY_TOKEN: ${{ secrets.LINE_NOTIFY_TOKEN }}
        run: python msci_monitor.py

      - name: 更新網頁數據檔 (data.json)
        run: |
          git config --global user.name "MSCI-Bot"
          git config --global user.email "bot@users.noreply.github.com"
          git add data.json
          git commit -m "Update 13:15 MSCI data" || exit 0
          git push
