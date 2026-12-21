# 成绩统计工具（grade_tracker）

成绩统计工具是一个面向课程作业场景的 Python 命令行小项目，用于练习 Git 分支管理、单元测试和开源协作流程。

项目可以录入学生的百分制成绩，计算平均分、最高分、最低分和及格率，支持从 CSV 文件批量导入成绩以及把成绩导出为 CSV 文件，帮助任课教师或学生快速完成小班成绩的统计与分析。

## 功能特性

- 录入成绩：按姓名录入 0~100 之间的百分制成绩，同名成绩自动覆盖；
- 成绩校验：非法成绩、空姓名会给出明确的 `ValueError` 提示；
- 统计分析：计算平均分、最高分、最低分和及格率，及格线可自定义；
- CSV 导入导出：`load_csv()` 批量导入成绩，`export_csv()` 导出当前成绩；
- 命令行运行：`python -m grade_tracker` 直接输出统计结果；
- 单元测试：使用 pytest 覆盖核心统计逻辑与命令行入口。

## 技术栈

- 编程语言：Python 3.10 及以上；
- 标准库：`argparse`、`csv`、`pathlib`；
- 测试框架：pytest；
- 版本控制：Git、GitHub。

## 项目结构

```text
open-source-project-yinhongxiang/
├── grade_tracker/          # 项目源码包
│   ├── __init__.py         # 包入口，导出 ScoreBook
│   ├── __main__.py         # 支持 python -m grade_tracker 运行
│   ├── cli.py              # 命令行参数解析与输出
│   └── core.py             # ScoreBook 核心统计逻辑
├── tests/                  # 单元测试
│   ├── test_core.py        # 核心统计逻辑测试
│   └── test_cli.py         # 命令行入口测试
├── data/
│   └── sample_scores.csv   # 示例成绩数据
├── LICENSE                 # MIT 许可证
├── README.md               # 项目说明
├── CONTRIBUTING.md         # 贡献指南
├── requirements.txt        # 开发依赖
└── .gitignore              # 忽略规则
```

## 运行环境

- 操作系统：Windows 10/11、Linux 或 macOS；
- Python：3.10 及以上版本；
- 开发依赖：pytest 8.0 及以上（仅运行测试时需要）。

## 安装与运行

```bash
# 克隆仓库
git clone git@github.com:yinhongxiang111/open-source-project-yinhongxiang.git
cd open-source-project-yinhongxiang

# 安装测试依赖
python -m pip install -r requirements.txt

# 运行示例数据
python -m grade_tracker --file data/sample_scores.csv

# 运行单元测试
python -m pytest -v
```

## 使用方法

1. 直接统计示例数据：

   ```bash
   python -m grade_tracker --file data/sample_scores.csv
   ```

   输出示例：

   ```text
   人数：5
   平均分：73.20
   最高分：90.00
   最低分：55.00
   及格率：80.00%
   ```

2. 自定义及格线（例如 70 分）：

   ```bash
   python -m grade_tracker --file data/sample_scores.csv --pass-line 70
   ```

3. 在 Python 代码中调用：

   ```python
   from grade_tracker import ScoreBook

   book = ScoreBook(pass_line=60)
   book.add("张三", 90)
   book.add("李四", 55)
   print(book.average(), book.pass_rate())
   ```

4. 成绩 CSV 文件格式为两列：`name,score`，每行一条记录。

## 许可证

本项目基于 [MIT License](LICENSE) 开源，允许自由使用、修改和分发，请保留版权和许可证声明。

## 参与贡献

欢迎通过 Issue 提出问题和改进建议，也欢迎 Fork 后提交 Pull Request。具体规范见 [CONTRIBUTING.md](CONTRIBUTING.md)。
