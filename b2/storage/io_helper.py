import os

def safe_create_dir(path):
    # Sử dụng os.makedirs kết hợp exist_ok=True để tạo thư mục lồng nhau an toàn tuyệt đối
    os.makedirs(path, exist_ok=True)