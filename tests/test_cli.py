from grade_tracker.cli import main


def test_cli_with_sample_file(capsys):
    code = main(["--file", "data/sample_scores.csv"])
    captured = capsys.readouterr().out
    assert code == 0
    assert "人数：5" in captured
    assert "平均分：73.20" in captured
    assert "及格率：80.00%" in captured
