def test_file_creation(tmp_path):
    # Arrange
    file_path = tmp_path / "test_file.txt"

    # Act
    file_path.write_text("Storage QA Test")

    # Assert
    assert file_path.exists()
    assert file_path.is_file()


def test_file_read_write(tmp_path):
    # Arrange
    file_path = tmp_path / "data.txt"
    expected_data = "Storage QA Automation Test"

    # Act
    file_path.write_text(expected_data)
    actual_data = file_path.read_text()

    # Assert
    assert actual_data == expected_data, "Data mismatch detected"


def test_file_size(tmp_path):
    # Arrange
    file_path = tmp_path / "size_test.bin"
    data = b"A" * 1024
    expected_size = len(data)

    # Act
    file_path.write_bytes(data)
    actual_size = file_path.stat().st_size

    # Assert
    assert actual_size == expected_size, "File size mismatch"


