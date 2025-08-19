# train_lightgbm.py 文件解析

## 文件概述
使用 `processed_data/` 训练 LightGBM 回归模型，评估与可视化，并输出预测结果至 `output/train_lgb/data/`。

## 入口与调用
- 对应入口阶段：`python run.py train_lgb`
- 直接运行：`python src/train_lightgbm.py`

## 主要函数
- `load_processed_data()`：从 `processed_data/` 加载四件套。
- `train_lightgbm_model(X_train, X_val, y_train, y_val)`：
  - 重要参数：`learning_rate=0.01`、`num_leaves=31`、`feature_fraction=0.8`、`bagging_fraction=0.8`。
  - 回调：早停100轮、每100轮打印评估。
  - 保存模型到 `processed_data/lightgbm_model.txt`。
- `evaluate_model(model, X_val, y_val)`：绘制 `lightgbm_prediction_vs_actual.png` 到 `output/train_lgb/image/`。
- `plot_feature_importance(model, X_train)`：保存 `feature_importance.png` 和 `feature_importance.csv`。
- `predict_test_data()`：生成 `lightgbm_submit_result.csv` 到 `output/train_lgb/data/`。

## 输入与输出
- 输入：`processed_data/*.joblib`
- 输出：
  - 图像：`output/train_lgb/image/{prediction_vs_actual, lightgbm_feature_importance}.png`
  - 数据：`output/train_lgb/data/{feature_importance.csv, lightgbm_submit_result.csv}`
  - 模型：`processed_data/lightgbm_model.txt`

## 注意事项
- 已设置 `verbosity=-1` 抑制冗余 Warning；如需调试可调高。
- 先运行 `preprocess` 生成输入数据。


