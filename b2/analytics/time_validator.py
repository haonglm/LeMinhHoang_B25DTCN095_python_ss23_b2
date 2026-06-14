from datetime import datetime

def parse_and_inspect_date(date_str):
    try:
        # Bẫy lỗi định dạng hoặc ngày không tồn tại (như ngày 31/06) bằng try-except
        valid_date = datetime.strptime(date_str, "%Y-%m-%d")
        return valid_date
    except ValueError:
        # Nếu dính dữ liệu ngày tháng lỗi, trả về None để hàm gọi tự xử lý bẫy lỗi biên
        return None