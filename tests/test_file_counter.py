from file_counter import file_counter

def test_file_counter_valid_file():
    assert 5 == file_counter.count_lines("testdata/file_with_5_lines.txt")

def test_file_counter_nonexistent_file():
    with pytest.raises(FileNotFoundError):
        file_counter.count_lines("testdata/nonexistent_file.txt")