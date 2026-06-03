'''
Phân tích
Vì các method strip(), title(), upper(), lower() không sửa trực tiếp chuỗi gốc mà chỉ tính toán và trả về một chuỗi mới
Do code gọi hàm nhưng để trống kết quả không trả về, nên dữ liệu vẫn cũ giữ nguyên
Giải pháp để xử lý chuỗi gán lại kết quả vào biến ( biến = biến.method() )
'''


student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

print(f"""
Họ tên: {student_name}
Mã học viên: {student_code}
Email: {email}
""")