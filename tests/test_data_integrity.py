
def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        while chunk := file.read(1024 * 1024):
            sha256.update(chunk)

    return sha256.hexdigest()

import hashlib
import shutil
import os

def calculate_hash(file_path):
    return hashlib.sha256(file_path.read_bytes()).hexdigest()


def test_file_integrity(tmp_path):
    # Arrange
    source = tmp_path / "original.txt"
    destination = tmp_path / "copied.txt"

    source.write_text("Storage QA Automation Test")
    original_hash = calculate_hash(source)

    # Act
    shutil.copyfile(source, destination)
    copied_hash = calculate_hash(destination)

    # Assert
    assert original_hash == copied_hash, "Data corruption detected"


def test_corrupted_file_detection(tmp_path):
    # Arrange
    source = tmp_path / "original.txt"
    destination = tmp_path / "corrupted.txt"

    source.write_text("Storage QA Test")
    original_hash = calculate_hash(source)

    # Act
    shutil.copyfile(source, destination)

    # Simulate data corruption
    destination.write_text("storage QA Test")
    corrupted_hash = calculate_hash(destination)

    # Assert
    assert source.stat().st_size == destination.stat().st_size
    assert original_hash != corrupted_hash, "Corruption was not detected"


def test_large_file_transfer(tmp_path):
    # Arrange
    source = tmp_path / "large_file.bin"
    destination = tmp_path / "copied_large_file.bin"
    file_size = 100 * 1024 * 1024
    chunk = b"A" * (1024 * 1024)

    with open(source, "wb") as file:
        for _ in range(100):
            file.write(chunk)

    original_hash = calculate_hash(source)

    # Act
    shutil.copyfile(source, destination)
    copied_hash = calculate_hash(destination)

    # Assert
    assert source.stat().st_size == file_size
    assert destination.stat().st_size == file_size
    assert original_hash == copied_hash, "Data corruption detected"

def test_overwrite_data_integrity(tmp_path):
    # Arrange
    source = tmp_path / "overwrite_test.bin"
    file_size = 2 * 1024 * 1024
    original_data = os.urandom(file_size)
    source.write_bytes(original_data)
    
    #Act
    new_file_size = 1 * 1024 * 1024
    new_data = os.urandom(new_file_size)
    source.write_bytes(new_data)   

    #Assert
    assert source.stat().st_size == new_file_size, "Wrong file size"
    assert source.read_bytes() == new_data, "Data corruption detected"

def test_partial_write_detection(tmp_path):
    #Arrange
    source = tmp_path / "partial_write.bin" 
    file_size = 10 * 1024 * 1024
    original_data = os.urandom(file_size)
   
    #Act
    partial_size = 5 * 1024 * 1024
    new_data = original_data[:partial_size]
    source.write_bytes(new_data)

    #Assert
    assert source.stat().st_size == partial_size, "unexpected partial file size"
    assert source.stat().st_size != file_size, "Partial write not detected"
    assert source.read_bytes() != original_data, "incomplete data not detected"
    assert source.read_bytes() == new_data, "Data corruption detected" 

