# Stage 01: Python 基础实战案例

目标：不用第三方库，只用 Python 标准库完成一份行情 CSV 的读取、收益率计算和摘要报告生成。

## 文件说明

- `data/prices.csv`：模拟股票日线行情数据。
- `case_01_read_prices.py`：读取 CSV 并打印前 10 行。
- `case_02_calculate_returns.py`：计算每日收益率并保存到 `outputs/daily_returns.csv`。
- `case_03_summary_report.py`：生成收益、波动、最高价、最低价、成交量等摘要报告。

## 运行方式

如果你使用 `pyenv`，本目录已经指定 Python 版本为 `3.12.13`，进入 `python/stage01` 后可以直接运行：

```bash
python case_01_read_prices.py
python case_02_calculate_returns.py
python case_03_summary_report.py
```

从项目根目录运行时，也可以使用：

```bash
python3 python/stage01/case_01_read_prices.py
python3 python/stage01/case_02_calculate_returns.py
python3 python/stage01/case_03_summary_report.py
```

也可以传入自定义路径：

```bash
python3 python/stage01/case_03_summary_report.py \
  --input python/stage01/data/prices.csv \
  --output python/stage01/outputs/summary_report.txt
```

## 练习目标

完成后你应该能掌握：

- CSV 文件读取和写入。
- 字符串、数字、列表、字典的组合使用。
- 函数拆分和返回值设计。
- 简单的错误处理。
- 使用 `argparse` 接收命令行参数。
- 把一次性脚本改造成可复用工具。
