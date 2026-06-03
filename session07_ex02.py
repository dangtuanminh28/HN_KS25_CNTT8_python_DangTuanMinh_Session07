'''
Phân tích
 transaction.strip() không gán giá trị gì nên chuỗi vẫn giữ 2 khoảng trắng
 transaction.split("-") khi tách dấu - sẽ bỏ chuỗi PYTHON-01 thành 2 phần PYTHON và 01
 split("-") mà parts chỉ có 3 phần tử:
    part[0]: dính cả tên và nửa mã khóa học
    part[1]: dính nửa mã khóa học còn lại, số tiền và trạng thái
    parts[2] và parts[3]: không tồn tại gọi parts[3] sẽ gây lỗi sập chương trình
  Vì dấu | trong chuỗi có khoảng trắng mỗi đoạn khi split() khoảng trắng xung quanh vẫn giữ, nên cần .strip() để tách phần tử riêng
  Biến amount khi nhận chuỗi "15000000" nên hệ thống sẽ hiểu là text(chuỗi) buộc phải ép kiểu int (số nguyên)
'''

# SỬa lại 
transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "
parts = transaction.strip().split("|")
student_name = parts[0].strip().title()
course_code = parts[1].strip().upper()

amount_raw = parts[2].strip()
amount_int = int(amount_raw)

amount_formatted = f"{amount_int:,}"

status = parts[3].strip().upper()

print(f"""
Khóa học: {course_code}
Số tiền: {amount_formatted} VND
Trạng thái {status}
""")