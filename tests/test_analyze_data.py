from src.analyze_data import read_expec_lines


def test_read_expec_lines_reads_file_and_returns_lines():
    lines = read_expec_lines()

    assert len(lines) > 1
    assert lines[0].startswith("time")
    assert "norm" in lines[0]

    first_data_row = lines[1].split()
    assert first_data_row[0] == "0.0000000000000"
    assert first_data_row[1] == "1.0000000000000"
    assert len(first_data_row) == 6
