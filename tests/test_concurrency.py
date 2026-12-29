import os
from concurrent.futures import ThreadPoolExecutor

def test_concurrent_file_writes(tmp_path):
    # Arrange
    num_users = 5
    file_size = 1 * 1024 * 1024

    def write_file(user_id):
        file_path = tmp_path / f"user_{user_id}.bin"
        data = os.urandom(file_size) 
        file_path.write_bytes(data)
	
        return file_path, data

    # Act
    with ThreadPoolExecutor(max_workers = num_users) as executor:
        results = list(executor.map(write_file, range(num_users)))

    # Assert
    assert len(results) == num_users

    for file_path, expected_data in results:
        assert file_path.exists()
        assert file_path.stat().st_size == file_size
        assert file_path.read_bytes() == expected_data

def test_concurrent_file_reads(tmp_path):
    # Arrange
    num_users = 5
    file_size = 1 * 1024 *1024 
   
    file_path = tmp_path / "shared_file.bin"
    data = os.urandom(file_size)
    file_path.write_bytes(data)
   
    def read_file(user_id):    
        actual_data = file_path.read_bytes()
        return actual_data

    # Act
    with ThreadPoolExecutor(max_workers = num_users) as executor:
        results = list(executor.map(read_file, range(num_users)))

    # Assert   
    assert len(results) == num_users

    for actual_data in results:
        assert len(actual_data) == file_size
        assert actual_data == data






