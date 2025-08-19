# view_data.py 文件解析（EDA）

## 文件概述
对 `data/used_car_train_20200313.csv` 进行探索性数据分析，输出基础统计、缺失值情况及多种可视化图，直接写入 `output/eda/image/`。

## 入口与调用
- 对应入口阶段：`python run.py eda`
- 直接运行：`python src/view_data.py`

## 核心步骤
- 多分隔符试探读取头部，辅助确认文件格式。
- 打印 info/head/columns/dtypes/describe/缺失值统计。
- 可视化：
  - 价格直方图：`price_distribution.png`
  - 品牌 Top10 条形图：`brand_distribution.png`
  - 数值相关性热力图：`correlation_heatmap.png`
  - 价格与关键特征散点：`price_vs_{power|kilometer|v_0|v_1|v_2}.png`

## 输入与输出
- 输入：`data/used_car_train_20200313.csv`
- 输出：`output/eda/image/*.png`（本脚本不写 data 子目录）

## 路径与目录约定
- 仅从 `data/` 读取；不依赖根目录。
- 直接将图像输出到 `output/eda/image/`。

## 常见问题
- 中文字体告警：已配置回退字体列表；若仍告警，建议安装 `Noto Sans CJK SC`。
- 数据分隔符：训练集以空格分隔读取。


