import os
import time

def test_read_write_throughput(tmp_path):
    # Arrange
    source = tmp_path / "performance_test.bin"
    file_size_mib = 50
    file_size = file_size_mib * 1024 * 1024
    data = os.urandom(file_size)

    # Act - Write
    start = time.perf_counter()
    source.write_bytes(data)
    stop = time.perf_counter()
    
    write_time = stop - start

    # Act - Read
    start = time.perf_counter()
    actual_data = source.read_bytes()
    stop = time.perf_counter()

    read_time = stop - start

    # Calculate throughput 
    write_speed = file_size_mib / write_time 
    read_speed = file_size_mib / read_time

    #Assert
    print(f"Write throughput: {write_speed: .2f} Mib/s")
    print(f"Read throughput: {read_speed:.2f} Mib/s")
    assert data == actual_data, "Data coruption detected"
    assert write_speed > 0, "Invalid write throughput"
    assert read_speed > 0, "Invalid read throughput"
   

