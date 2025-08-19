## 文件解析：model_ensemble.py

### 文件概述
- 融合 XGBoost 与 LightGBM 的预测结果，默认等权平均，并输出融合分析图与最终提交文件。
- 读写均在 `output/` 分阶段目录内完成。

### 入口与调用
- 对应入口阶段：`python run.py ensemble`
- 直接运行：`python src/model_ensemble.py`

### 核心流程
1. `load_predictions()`：
   - 加载 `output/train_xgb/data/submit_result-xgboost.csv` 与 `output/train_lgb/data/lightgbm_submit_result.csv`。
   - 校验 `SaleID` 完全一致。
2. `ensemble_predictions(xgb_pred, lgb_pred, weights=(0.5, 0.5))`：
   - 等权或自定义权重加权平均，输出融合结果 DataFrame。
3. `analyze_predictions(...)`：
   - 输出统计描述、两个模型相关性、差异分布，并保存 `ensemble_analysis.png` 至 `output/ensemble/image/`。
4. `save_ensemble_result(ensemble_pred)`：保存融合结果为 `output/ensemble/data/submit_result.csv`。

### 输入与输出
- 输入：
  - `output/train_xgb/data/submit_result-xgboost.csv`
  - `output/train_lgb/data/lightgbm_submit_result.csv`
- 输出：
  - 图像：`output/ensemble/image/ensemble_analysis.png`
  - 数据：`output/ensemble/data/submit_result.csv`

### 注意事项
- 融合前务必先完成 XGBoost 与 LightGBM 的预测导出。
- 权重需满足和为 1。
