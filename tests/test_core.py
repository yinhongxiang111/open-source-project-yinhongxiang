import pytest

from grade_tracker import ScoreBook


@pytest.fixture
def book():
    b = ScoreBook()
    b.add("张三", 90)
    b.add("李四", 55)
    b.add("王五", 72)
    return b


def test_add_and_len(book):
    assert len(book) == 3
    assert book.scores == [90.0, 55.0, 72.0]


def test_average(book):
    assert book.average() == 72.33


def test_highest_and_lowest(book):
    assert book.highest() == 90
    assert book.lowest() == 55


def test_pass_rate(book):
    assert book.pass_rate() == 0.6667


def test_pass_line_can_be_customized():
    b = ScoreBook(pass_line=70)
    b.add("张三", 68)
    b.add("李四", 70)
    assert b.pass_rate() == 0.5


def test_invalid_score_raises():
    with pytest.raises(ValueError):
        ScoreBook().add("测试", 120)
    with pytest.raises(ValueError):
        ScoreBook().add("测试", -1)


def test_empty_name_raises():
    with pytest.raises(ValueError):
        ScoreBook().add("   ", 80)


def test_duplicate_name_overwrites():
    b = ScoreBook()
    b.add("张三", 60)
    b.add("张三", 80)
    assert len(b) == 1
    assert b.highest() == 80


def test_csv_roundtrip(tmp_path, book):
    target = tmp_path / "scores.csv"
    book.export_csv(target)
    other = ScoreBook()
    other.load_csv(target)
    assert other.scores == book.scores


def test_load_csv_with_utf8_bom(tmp_path):
    """Excel 导出的 UTF-8 CSV 带 BOM，导入时应自动去除 BOM。"""
    target = tmp_path / "scores_bom.csv"
    content = "name,score" + chr(10) + "张三,90" + chr(10) + "李四,55" + chr(10)
    target.write_bytes((chr(0xFEFF) + content).encode("utf-8"))
    book = ScoreBook()
    book.load_csv(target)
    assert len(book) == 2
    assert book.average() == 72.5
