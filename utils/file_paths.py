# -*- coding: utf-8 -*-
"""
路径工具：集中维护常用文件名，避免魔法字符串散落

说明：
- 为不改动现有脚本，当前仅提供常量；后续可逐步替换到各脚本
"""

TRAIN_CSV = "used_car_train_20200313.csv"
TEST_CSV = "used_car_testB_20200421.csv"
SAMPLE_SUBMIT_CSV = "used_car_sample_submit.csv"

# 处理后数据
X_TRAIN = "processed_data/X_train.joblib"
X_VAL = "processed_data/X_val.joblib"
Y_TRAIN = "processed_data/y_train.joblib"
Y_VAL = "processed_data/y_val.joblib"
TEST_DATA = "processed_data/test_data.joblib"
SALE_IDS = "processed_data/sale_ids.joblib"
LABEL_ENCODERS = "processed_data/label_encoders.joblib"

# 特征工程后数据
FE_X_TRAIN = "processed_data/fe_X_train.joblib"
FE_X_VAL = "processed_data/fe_X_val.joblib"
FE_Y_TRAIN = "processed_data/fe_y_train.joblib"
FE_Y_VAL = "processed_data/fe_y_val.joblib"
FE_TEST_DATA = "processed_data/fe_test_data.joblib"
FE_SALE_IDS = "processed_data/fe_sale_ids.joblib"
FE_CAT_FEATURES = "processed_data/fe_cat_features.joblib"


