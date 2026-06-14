import math

def calculate_disk_blocks(size_bytes, block_size=4096):
    # Sử dụng hàm math.ceil để làm tròn lên chính xác số khối phân vùng ổ đĩa chiếm dụng
    blocks_needed = math.ceil(size_bytes / block_size)
    return blocks_needed