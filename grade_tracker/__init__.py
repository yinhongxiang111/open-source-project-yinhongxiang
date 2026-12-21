"""成绩统计工具 grade_tracker。

一个用于练习开源协作流程的小型 Python 项目：录入百分制成绩，
统计平均分、最高分、最低分和及格率，并支持 CSV 导入导出。
"""

from .core import ScoreBook

__all__ = ["ScoreBook"]
__version__ = "1.0.0"
