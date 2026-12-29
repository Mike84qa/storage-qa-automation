import pytest
import os

def test_read_nonexistent_file(tmp_path):
    #Arrange
    file_path = tmp_path / "missing_file.bin"

    #Act & Assert
    with pytest.raises(FileNotFoundError):
        file_path.read_bytes()

def test_write_to_readonly_file(tmp_path):
    #Arrange
    file_path = tmp_path / "readonly_file.bin"
    file_size = 1024
    data = os.urandom(file_size)
    file_path.write_bytes(data)
    file_path.chmod(0o400)

    #Act & Assert
    with pytest.raises(PermissionError):
        file_path.write_bytes(b"New data")
    
    #Data Integrity
    actual_data = file_path.read_bytes()
    assert data == actual_data, "Data corruption detected"

    actual_file_size = file_path.stat().st_size
    assert file_size == actual_file_size, "Wrong file size"


