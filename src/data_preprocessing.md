# data_preprocessing.py 文件解析

## 文件概述
对原始训练/测试数据进行基础清洗与编码，完成特征/目标拆分与训练集-验证集划分，并将中间结果持久化到 `processed_data/`（项目根目录共享缓存）。

## 入口与调用
- 对应入口阶段：`python run.py preprocess`
- 直接运行：`python src/data_preprocessing.py`

## 主要函数与职责
- `process_date(date_str)`：将形如 `YYYYMMDD` 的日期解析为年/月/日/日期；异常或非法日期返回 NaN。
- `analyze_categorical_features(data)`：打印指定分类特征的唯一值统计（用于可视化排查）。
- `process_data(data, label_encoders=None, is_train=True)`：
  - 生成日期派生特征（年/月/日、与基准日的天数差、车龄等）。
  - 对分类特征使用 `LabelEncoder`（训练时拟合并返回编码器，预测/验证时用已拟合的编码器）。
- `process_and_save_data()`：
  - 读取训练集 `data/used_car_train_20200313.csv`（空格分隔）。
  - 执行特征工程与 `train_test_split`。
  - 保存至 `processed_data/`：`X_train.joblib`、`X_val.joblib`、`y_train.joblib`、`y_val.joblib`、`label_encoders.joblib`。
- `process_test_data(label_encoders)`：
  - 读取测试集 `data/used_car_testB_20200421.csv`。
  - 使用训练阶段的编码器进行一致化编码。
  - 保存至 `processed_data/`：`test_data.joblib`、`sale_ids.joblib`。

## 输入与输出
- 输入：
  - 原始训练数据：`data/used_car_train_20200313.csv`
  - 原始测试数据：`data/used_car_testB_20200421.csv`
- 输出（项目根目录共享缓存）：
  - `processed_data/X_train.joblib`
  - `processed_data/X_val.joblib`
  - `processed_data/y_train.joblib`
  - `processed_data/y_val.joblib`
  - `processed_data/label_encoders.joblib`
  - `processed_data/test_data.joblib`
  - `processed_data/sale_ids.joblib`

## 路径与目录约定
- 原始数据固定在 `data/` 下。
- 本脚本不在根目录生成可视化/CSV；仅向 `processed_data/` 写入缓存文件。

## 常见问题
- 原始 CSV 找不到：确认文件位于 `data/`，且分隔符为空格；不要依赖根目录符号链接。
- 类别值“未知”处理：预测阶段不在本脚本中进行，保持与训练编码器一致。

## 与其他阶段的关系
- 下游训练脚本（XGBoost/LightGBM/CatBoost）均依赖本脚本生成的 `processed_data/*.joblib`。


