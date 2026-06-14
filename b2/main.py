# lạm dụng from math import * là một Anti-pattern vì nó sẽ nạp bừa bãi toàn bộ các hàm trong thư viện math vào file hiện tại, nếu trong code có một hàm trùng tên thì nó sẽ đè lên gây lỗi logic
# thư viện os cung cấp hàm tối ưu hơn là os.makedirs(path, exist_ok=True)
# sơ đồ thứ tự package như em đã để b2

from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date

# Danh sách tệp tin truyền về từ phòng hậu kỳ
raw_files = [
    {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"},
    {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"},
    {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"}
]

if __name__ == '__main__':
    print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")
    
    # Khởi tạo hạ tầng lưu trữ gốc an toàn
    safe_create_dir("media_vault")
    print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
    print("-" * 75)
    
    success_count = 0
    
    for file_record in raw_files:
        filename = file_record["filename"]
        size_bytes = file_record["size_bytes"]
        upload_at = file_record["upload_at"]
        
        print(f"[TỆP TIN: {filename}]")
        
        # 1. Kiểm tra tính hợp lệ của mốc thời gian upload
        inspected_date = parse_and_inspect_date(upload_at)
        
        if inspected_date is None:
            print(f" + Trạng thái phân loại: 🔴 THẤT BẠI (Lỗi: Định dạng ngày upload '{upload_at}' không tồn tại)\n")
            continue
            
        # 2. Tính số khối ổ đĩa chiếm dụng bằng hàm chuẩn hóa làm tròn lên
        disk_blocks = calculate_disk_blocks(size_bytes, block_size=4096)
        
        # 3. Phân loại thư mục lưu trữ dựa trên đuôi mở rộng của tệp tin
        file_extension = filename.split(".")[-1].lower()
        media_type = "video" if file_extension == "mp4" else "audio"
        
        # Tạo đường dẫn lưu trữ lồng nhau dạng: media_vault/audio hoặc media_vault/video
        target_path = f"media_vault/{media_type}"
        safe_create_dir(target_path)
        
        print(f" + Dung lượng thực tế: {size_bytes:,} Bytes")
        print(f" + Số khối phân vùng (4KB Block): {disk_blocks} Blocks")
        print(f" + Trạng thái phân loại: 🟢 HỢP LỆ (Lưu trữ vào thư mục '{media_type}')\n")
        
        success_count += 1
        
    print("========================================================")
    print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{len(raw_files)} tệp tin thành công. Hệ thống ổn định.")