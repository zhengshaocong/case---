# train_xgboost.py 文件解析

## 文件概述
使用 `processed_data/` 的训练/验证集训练 XGBoost 回归模型，评估并可视化，保存预测文件至 `output/train_xgb/data/`。

## 入口与调用
- 对应入口阶段：`python run.py train_xgb`
- 直接运行：`python src/train_xgboost.py`

## 主要函数
- `load_processed_data()`：从 `processed_data/` 加载 `X_train/X_val/y_train/y_val`。
- `train_xgboost_model(X_train, X_val, y_train, y_val)`：
  - 关键参数：`learning_rate=0.01`、`max_depth=6`、`n_estimators=8000`、早停 100。
  - `eval_set` 同时包含训练与验证集，`verbose=100`。
  - 保存模型到 `processed_data/xgboost_model.joblib`。
- `evaluate_model(model, X_val, y_val)`：计算 RMSE/MAE/R2，绘制 `prediction_vs_actual.png` 到 `output/train_xgb/image/`。
- `plot_feature_importance(model, X_train)`：保存 `feature_importance.png` 至 `output/train_xgb/image/`。
- `predict_test_data()`：
  - 读取 `processed_data/test_data.joblib` 与 `sale_ids.joblib`。
  - 生成 `submit_result-xgboost.csv` 至 `output/train_xgb/data/`。

## 输入与输出
- 输入：`processed_data/*.joblib`
- 输出：
  - 图像：`output/train_xgb/image/prediction_vs_actual.png`、`feature_importance.png`
  - CSV：`output/train_xgb/data/submit_result-xgboost.csv`
  - 模型：`processed_data/xgboost_model.joblib`

## 注意事项
- 训练集来自 `data_preprocessing.py`；需先运行 `preprocess`。
- 早停依赖验证集，建议固定随机种子以复现。


