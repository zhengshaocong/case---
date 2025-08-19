#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
程序启动入口

说明：
- 不改动现有各训练/预测脚本的位置，统一通过子进程调用，确保原有相对路径行为不变
- 通过参数选择要执行的阶段或一键全流程
"""

import argparse
import subprocess
import sys
from pathlib import Path
import shutil
from typing import List


def run_python(script_path: Path) -> int:
    """以子进程方式运行指定 Python 脚本（在项目根目录运行），返回退出码"""
    if not script_path.exists():
        print(f"找不到脚本：{script_path}")
        return 1
    print("")
    print(f"-test-- 开始执行脚本：{script_path}", flush=True)
    print("")
    # 在项目根目录运行脚本，确保相对路径正确
    project_root = Path(__file__).resolve().parent
    result = subprocess.run([sys.executable, str(script_path)], cwd=project_root)
    print("")
    print(f"-test-- 结束执行脚本：{script_path}，退出码：{result.returncode}", flush=True)
    print("")
    return result.returncode


def _ensure_dirs(paths: List[Path]) -> None:
    for p in paths:
        p.mkdir(parents=True, exist_ok=True)


def collect_outputs(project_root: Path) -> None:
    """将根目录新产出的常见结果文件移动到 output/，保持根目录整洁"""
    output_dir = project_root / "output"
    _ensure_dirs([output_dir])

    patterns = [
        "*.png",
        "*.csv",
        "*.tsv",
        "*.joblib",
        "*.cbm",
        "*.txt",
        "*.json",
    ]
    # 保留这些文件在根目录（不移动）
    keep_names = {
        "used_car_train_20200313.csv",
        "used_car_testB_20200421.csv",
        "used_car_sample_submit.csv",
    }

    moved = 0
    for pattern in patterns:
        for f in project_root.glob(pattern):
            if f.is_symlink() or f.name in keep_names:
                continue
            # 已在 output/ 下的不处理
            if f.parent == output_dir:
                continue
            try:
                shutil.move(str(f), str(output_dir / f.name))
                moved += 1
            except Exception as e:
                print("")
                print(f"-test-- 移动文件失败：{f} -> {output_dir}: {e}")
                print("")
    if moved:
        print("")
        print(f"-test-- 已整理输出文件到 {output_dir}，数量：{moved}")
        print("")


def main() -> int:
    project_root = Path(__file__).resolve().parent

    parser = argparse.ArgumentParser(description="二手车价格预测 - 启动入口")
    parser.add_argument(
        "stage",
        choices=[
            "eda",
            "preprocess",
            "fe_catboost",
            "train_xgb",
            "train_lgb",
            "train_cat",
            "predict_cat",
            "ensemble",
            "all",
        ],
        help="选择要执行的阶段；all 为全流程",
    )
    args = parser.parse_args()

    # 现有脚本路径（已移动到 src/ 目录）
    scripts = {
        "eda": project_root / "src" / "view_data.py",
        "preprocess": project_root / "src" / "data_preprocessing.py",
        # 高级特征工程 + CatBoost 建模（该脚本内部含训练与产物输出）
        "fe_catboost": project_root / "src" / "feature_engineering_and_catboost.py",
        "train_xgb": project_root / "src" / "train_xgboost.py",
        "train_lgb": project_root / "src" / "train_lightgbm.py",
        "train_cat": project_root / "src" / "train_catboost.py",
        "predict_cat": project_root / "src" / "predict_catboost.py",
        "ensemble": project_root / "src" / "model_ensemble.py",
    }

    if args.stage == "all":
        stages = [
            "eda",
            "preprocess",
            "fe_catboost",
            "train_xgb",
            "train_lgb",
            "train_cat",
            "predict_cat",
            "ensemble",
        ]
        for s in stages:
            code = run_python(scripts[s])
            if code != 0:
                print("")
                print(f"-test-- 阶段失败：{s}，退出码：{code}")
                print("")
                return code
            collect_outputs(project_root)
        return 0

    # 单阶段执行
    code = run_python(scripts[args.stage])
    collect_outputs(project_root)
    return code


if __name__ == "__main__":
    sys.exit(main())


