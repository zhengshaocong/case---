# train_catboost.py 文件解析

## 文件概述
从 `processed_data/` 加载数据训练 CatBoost，评估并输出可视化与预测结果。

## 入口与调用
- 对应入口阶段：`python run.py train_cat`
- 直接运行：`python src/train_catboost.py`

## 主要函数
- `load_processed_data()`：加载 `X_train/X_val/y_train/y_val`。
- `train_catboost_model(X_train, X_val, y_train, y_val)`：
  - 关键参数：`iterations=20000`、`learning_rate=0.01`、`depth=6`、`od_wait=100`、`loss_function=MAE`。
  - 保存模型到 `processed_data/catboost_model.cbm`。
- `evaluate_model(model, X_val, y_val)`：绘制 `catboost_prediction_vs_actual.png` 到 `output/train_cat/image/`。
- `plot_feature_importance(model, X_train)`：保存 `catboost_feature_importance.png` 与 `catboost_feature_importance.csv`。
- `predict_test_data()`：读取 `processed_data/test_data.joblib` 和 `sale_ids.joblib`，输出 `catboost_submit_result.csv` 到 `output/train_cat/data/`。

## 输入与输出
- 输入：`processed_data/*.joblib`
- 输出：
  - 图像：`output/train_cat/image/catboost_prediction_vs_actual.png`
  - 数据：`output/train_cat/data/catboost_feature_importance.csv`、`catboost_submit_result.csv`
  - 模型：`processed_data/catboost_model.cbm`

## 注意事项
- 需先运行 `preprocess`；CatBoost 训练较久，建议保留早停与 `use_best_model=True`。


