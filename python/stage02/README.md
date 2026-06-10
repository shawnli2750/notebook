# Stage 02: 数据分析基础实战案例

目标：使用 `pandas`、`NumPy` 和 `matplotlib` 完成金融时间序列数据的清洗、指标计算和可视化。

## 安装依赖

本目录使用 `pyenv` 指定 Python `3.12.13`。第一次运行前，在 `python/stage02` 目录执行：

```bash
python -m pip install -r requirements.txt
```

## 文件说明

- `data/raw_prices.csv`：包含 3 个模拟资产的日线行情，刻意包含 1 个缺失值和 1 行重复数据。
- `case_01_clean_prices.py`：用 pandas 清洗行情数据。
- `case_02_analyze_returns.py`：计算每日收益、累计收益、年化波动率、最大回撤和相关性矩阵。
- `case_03_plot_curves.py`：绘制价格曲线、累计收益曲线和回撤曲线。

## 运行方式

```bash
python case_01_clean_prices.py
python case_02_analyze_returns.py
python case_03_plot_curves.py
```

## 产出文件

- `outputs/clean_prices.csv`
- `outputs/daily_returns.csv`
- `outputs/cumulative_returns.csv`
- `outputs/metrics.csv`
- `outputs/correlation_matrix.csv`
- `charts/price_curves.png`
- `charts/cumulative_returns.png`
- `charts/drawdowns.png`

## 学习重点

- 用 `pandas.read_csv` 读取数据。
- 用 `drop_duplicates`、`ffill`、类型转换处理脏数据。
- 用 `pivot` 将长表转换为宽表。
- 用 `pct_change` 计算收益率。
- 用 `cumprod` 计算累计收益曲线。
- 用 `cummax` 和除法计算回撤。
- 用 `corr` 计算资产相关性。
- 用图表解释收益和风险。
