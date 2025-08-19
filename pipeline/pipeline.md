# pipeline 目录说明

目前本项目的流程由根目录下的各脚本分别承担（不迁移原脚本）：
- `view_data.py`：数据探索
- `data_preprocessing.py`：基础预处理
- `feature_engineering_and_catboost.py`：高级特征工程与 CatBoost 训练
- `train_xgboost.py` / `train_lightgbm.py` / `train_catboost.py`：分别训练模型
- `predict_catboost.py`：基于特征工程后的数据进行 CatBoost 预测
- `model_ensemble.py`：模型融合

统一调度入口：`run.py` 可串联执行上述阶段，避免手动逐个运行。

后续若需要将流程模块化（如函数化拆分、Pipeline 类等），可在此目录新增：
- 数据读取与校验模块
- 特征工程流水线模块
- 训练器与评估器模块
- 预测与提交模块

> 现阶段保持非侵入式：不改变原脚本内相对路径与执行方式，仅通过入口脚本协调整体流程。
