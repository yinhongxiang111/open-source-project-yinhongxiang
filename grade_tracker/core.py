"""核心统计逻辑：ScoreBook 负责保存成绩并给出统计结果。"""

from __future__ import annotations

import csv
from pathlib import Path


class ScoreBook:
    """记录若干学生的百分制成绩，并提供常用统计。"""

    def __init__(self, pass_line: int = 60) -> None:
        if not 0 <= pass_line <= 100:
            raise ValueError("及格线必须在 0 到 100 之间")
        self.pass_line = pass_line
        self._scores: dict[str, float] = {}

    def add(self, name: str, score: float) -> None:
        """录入一条成绩；成绩范围 0~100，同名学生会覆盖旧值。"""
        if not isinstance(score, (int, float)):
            raise TypeError("成绩必须是数字")
        if not 0 <= score <= 100:
            raise ValueError("成绩必须在 0 到 100 之间")
        name = name.strip()
        if not name:
            raise ValueError("姓名不能为空")
        self._scores[name] = float(score)

    @property
    def scores(self) -> list[float]:
        return list(self._scores.values())

    def __len__(self) -> int:
        return len(self._scores)

    def average(self) -> float:
        """返回平均分，保留两位小数。"""
        return round(sum(self._scores.values()) / len(self._scores), 2)

    def highest(self) -> float:
        """返回最高分。"""
        return max(self._scores.values())

    def lowest(self) -> float:
        """返回最低分。"""
        return min(self._scores.values())

    def pass_rate(self) -> float:
        """返回及格率（0~1），保留四位小数。"""
        passed = sum(1 for score in self._scores.values() if score >= self.pass_line)
        return round(passed / len(self._scores), 4)

    def load_csv(self, path: str | Path) -> None:
        """从 CSV 文件批量导入成绩，文件需包含 name,score 两列。"""
        # 使用 utf-8-sig 兼容 Excel 导出的带 BOM 的 CSV 文件
        with open(path, newline="", encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                self.add(row["name"], float(row["score"]))

    def export_csv(self, path: str | Path) -> None:
        """把当前成绩导出为 CSV 文件。"""
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["name", "score"])
            for name, score in self._scores.items():
                writer.writerow([name, score])
