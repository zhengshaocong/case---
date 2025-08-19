# -*- coding: utf-8 -*-
"""
全局配置

说明：
- 仅提供统一的路径与常量定义；不改动现有脚本的默认行为
- 现有脚本仍使用其内部硬编码路径；如需统一改造，可逐步引入本配置
"""

from pathlib import Path


PROJECT_ROOT: Path = Path(__file__).resolve().parents[1]

# 数据与产出目录（与现有脚本保持一致的相对路径）
DATA_DIR: Path = PROJECT_ROOT
PROCESSED_DIR: Path = PROJECT_ROOT / "processed_data"
TEMP_DIR: Path = PROJECT_ROOT / "temp"
OUTPUT_DIR: Path = PROJECT_ROOT


def ensure_dirs() -> None:
    """按需创建常用目录"""
    for p in [PROCESSED_DIR, TEMP_DIR]:
        p.mkdir(parents=True, exist_ok=True)


