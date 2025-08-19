## 文件解析：predict_catboost.py

### 文件概述
- 基于已训练的 `fe_catboost_model.cbm` 与特征工程产物对测试集进行预测，处理分类特征缺失/类型问题，输出提交文件。

### 入口与调用
- 对应入口阶段：`python run.py predict_cat`
- 直接运行：`python src/predict_catboost.py`

### 核心流程
1. `load_test_data()`：优先从 `processed_data/fe_test_data.joblib` 与 `fe_sale_ids.joblib` 读取测试特征与 SaleID。
2. `load_model_and_cat_features()`：加载 `processed_data/fe_catboost_model.cbm` 与 `fe_cat_features.joblib`（若缺失尝试从模型获取）。
3. `preprocess_test_data(test_data, cat_features)`：
   - 对所有可能的分类列进行缺失填充（'未知'）并统一转字符串；兼容 `category` 类型列需先扩展类别后再填充。
4. `predict_prices(model, test_data_clean, test_ids, cat_features)`：
   - 尝试基于 `Pool` 预测；异常时回退为不指定 `cat_features` 的预测。
5. `save_predictions(test_ids, predictions)`：输出 `output/predict_cat/data/fe_catboost_submit_result.csv` 并打印统计信息。

### 输入与输出
- 输入：`processed_data/fe_test_data.joblib`、`fe_sale_ids.joblib`、`fe_catboost_model.cbm`、`fe_cat_features.joblib`
- 输出：`output/predict_cat/data/fe_catboost_submit_result.csv`

### 注意事项
- 该脚本依赖“高级特征工程+CatBoost”阶段的中间缓存与模型文件，需先行运行或准备好缓存。
