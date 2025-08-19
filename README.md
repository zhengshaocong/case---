# 二手车价格预测 - 使用说明

本项目包含二手车价格预测的完整流程：数据探索、预处理、特征工程、训练（XGBoost/LightGBM/CatBoost）、预测与模型融合。

## 快速开始

1. 准备数据：将 `used_car_train_20200313.csv`、`used_car_testB_20200421.csv` 放入 `data/` 目录（根目录有兼容链接）。
2. 创建虚拟环境并安装依赖（示例）：
   ```bash
   python3 -m venv .venv && source .venv/bin/activate
   pip install -U pip
   pip install pandas numpy scikit-learn xgboost lightgbm catboost seaborn matplotlib joblib
   ```
3. 通过启动脚本运行：
   ```bash
   # 查看可选阶段
   python run.py -h

   # 单阶段
   python run.py eda
   python run.py preprocess
   python run.py fe_catboost
   python run.py train_xgb
   python run.py train_lgb
   python run.py train_cat
   python run.py predict_cat
   python run.py ensemble

   # 全流程（顺序执行所有阶段）
   python run.py all
   ```

## 目录结构

已按功能归类：
- 原始/临时数据：`data/`
- 产物与可视化：`output/`（分阶段归档：`eda/`、`train_xgb/`、`train_lgb/`、`train_cat/`、`fe_catboost/`、`predict_cat/`、`ensemble/`，以及共享的 `processed_data/`、`catboost_info/`）
- 工具与配置：`utils/`、`config/`

详见 `项目文档.md` 获取完整结构与数据流向说明。

## 规范与说明

- 不随意移动/改名现有脚本。统一通过 `run.py` 调度，保证原相对路径逻辑不变。
- 临时/测试文件请放在 `data/temp/`；所有训练/预测产物直接写入各自 `output/<stage>/image|data` 子目录。
- 字体与日志：已为 Matplotlib 配置中文字体回退列表；LightGBM 降低日志等级抑制无关告警。
- 终端意外触发程序处理：见 `.cursor/autorun_xgboost.mdc`。


