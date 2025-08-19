## 文件解析：feature_engineering_and_catboost.py

### 文件概述
- 合并训练/测试数据执行高级特征工程，切分回训练/验证/测试，训练 CatBoost，评估与可视化，并生成提交结果。
- 可视化与 CSV 直接写入 `output/fe_catboost/image|data`；中间缓存写入根目录共享缓存 `processed_data/`。

### 入口与调用
- 对应入口阶段：`python run.py fe_catboost`
- 直接运行：`python src/feature_engineering_and_catboost.py`

### 核心流程
1. `load_data()`：读取 `data/used_car_train_20200313.csv` 与 `data/used_car_testB_20200421.csv`。
2. `preprocess_data(train_data, test_data)`：合并数据、增加 `source` 标签；提取 `y=train.price` 与 `SaleID`。
3. `create_time_features(data)`：日期标准化（coerce 无效值）、车辆年龄（天/年）、季节、每年公里数、注册与创建的年月日等。
4. `create_car_features(data)`：
   - 缺失值标记（`*_missing`）与中位数填充（`power/kilometer/v_0...`）。
   - 交互与组合（如 `power_displacement_ratio`、`brand_model`）。
   - 异常值裁剪（分位数 + IQR）。
5. `create_statistical_features(data, train_idx)`：仅基于训练集计算 `brand/model/age_segment` 的均值/中位数/标准差等并回填，全列按中位数补齐缺失。
6. `encode_categorical_features(data)`：
   - 对 `model/brand/bodyType/fuelType/gearbox/notRepairedDamage` 做频率编码。
   - 分类列统一 `astype('object')->where(notna,'未知')->astype('str')`，避免训练/预测时 Pool 构建报错。
7. `feature_selection(data, categorical_cols)`：删除无用列（`regDate/creatDate/price/SaleID/name/offerType/seller/source`），补充 `age_segment/brand_model` 到分类列表，并将其 `astype('category')`。
8. 按 `source` 恢复 `train_idx/test_idx`，构造 `X_train_full/X_test`，再 `train_test_split` 得到 `X_train/X_val/y_train/y_val`。
9. 持久化中间结果（`processed_data/fe_*.joblib`、`fe_cat_features.joblib`、`fe_catboost_model.cbm`）。
10. `train_catboost_model(...)`：基于 `Pool` 训练（Bayesian bootstrap、MAE、早停等），保存 `processed_data/fe_catboost_model.cbm`。
11. `evaluate_model(...)`：计算 RMSE/MAE/R2；保存 `fe_catboost_prediction_vs_actual.png` 至 `output/fe_catboost/image/`。
12. `plot_feature_importance(...)`：保存前 20 特征重要性图与完整 CSV 到 `output/fe_catboost/image|data/`。
13. `predict_test_data(...)`：构建测试 `Pool` 前统一分类列字符串化与缺失填充，输出 `fe_catboost_submit_result.csv` 到 `output/fe_catboost/data/`。

### 输入与输出
- 输入：`data/used_car_train_20200313.csv`、`data/used_car_testB_20200421.csv`
- 输出：
  - 中间缓存：`processed_data/fe_X_train.joblib`、`fe_X_val.joblib`、`fe_y_train.joblib`、`fe_y_val.joblib`、`fe_test_data.joblib`、`fe_sale_ids.joblib`、`fe_cat_features.joblib`、`fe_catboost_model.cbm`
  - 图像：`output/fe_catboost/image/{fe_catboost_prediction_vs_actual, fe_catboost_feature_importance}.png`
  - 数据：`output/fe_catboost/data/fe_catboost_feature_importance.csv`、`fe_catboost_submit_result.csv`

### 注意事项
- 分类特征在训练与预测前均保证字符串化并处理缺失，避免 `Pool` 构建报错。
- 训练耗时较长；如仅验证流程，可临时跳过该阶段。
