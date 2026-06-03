'''
Input 
  raw_data chứa dữ liệu thô string(chuỗi)
  choice chứa lựa chọn chức năng  string(chuỗi)
  id_search ở chức năng 3 nhập id cần tìm kiếm  string(chuỗi)

Output
  Chức năng 1: in dữ liệu thô raw_data
  Chức năng 2: in các thông tin ID, Họ tên, SĐT, Phòng ban đã được lọc sạch khoảng trắng thừa, viết hoa, thường
  Chức năng 3: thông tin chi tiết id nhân viên trùng hoặc không tồn tại
  Chức năng 4: in ra thông báo và thoát chương trình
  Chức năng còn lại: in ra "Lựa chọn không hợp lệ, vui lòng nhập lại!"

Giải pháp
  .split() để tách chuỗi bằng cách biến raw_data có ký tự | để tách  từng nhân viên, sau đó tách chuỗi bằng dấu ; để lấy thuộc tính
  .strip(): Loại bỏ toàn bộ khoảng trắng thừa ở đầu và cuối
  .upper(): Chuyển đổi toàn bộ ký tự sang chữ in hoa
  .title(): Viết hoa chữ cái đầu tiên của mỗi từ
  .replace(): Dùng để tìm và xóa bỏ hoàn toàn các ký tự dấu gạch ngang -
  .isdigit(): Kiểm tra có phải là số không
  slicing để lấy ra các ký tự số điện thoại rồi nối chuỗi *** để ẩn thông tin

Mô tả luồng
Bước 1: Khởi tạo dữ liệu thô raw_data
Bước 2: Vòng lặp while True hiển thị 4 chức năng và biến choice cho người dùng lựa chọn
Bước 3: Điều kiện if elif else
    choice == '1': In trực tiếp chuỗi thô và quay lại while
    choice == '2': Tách chuỗi bằng dấu | để lấy danh sách nhân viên
        - Chạy vòng lặp for qua từng người: Tách tiếp bằng dấu ;
        - Chuẩn hóa chữ hoa, thường cho các trường thông tin
        - Điều kiện điện thoại: xóa dấu -
          Nếu là số che số bằng ký tự *****
          Nếu là chữ hiển thị "Invalid Format"
        - In kết quả ròi quay về while
    choice == '3': 
        - Nhập ID cần tìm, tự động xóa khoảng trắng và viết hoa
        - Duyệt qua danh sách để so sánh:
          Nếu trùng in thông tin nhân viên ấy
          Nếu ko thấy in ra "Không tìm thấy nhân viên"
        - Quay về vòng lặp
    choice == '4': in thông báo "Thoát chương trình" và break luôn vòng lặp
    else : sẽ thông báo nhập lại nếu người dùng nhập sai và vòng lại cho đến khi nào thỏa mãn
'''

raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("""
===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa dữ liệu và in báo cáo
3. Tìm kiếm nhân viên theo mã ID
4. Thoát chương trình
""")
    
    choice = input("Mời bạn chọn chức năng (1-4): ").strip()
    
    if choice == '1':
        print("\n--- CHUỖI DỮ LIỆU GỐC ---")
        print(raw_data)
        print("-------------------------")
        
    elif choice == '2':
        print("\n" + "="*70)
        print(f"{'ID':<10}{'HỌ TÊN':<20}{'SỐ ĐIỆN THOẠI':<18}{'PHÒNG BAN':<10}")
        print("="*70)
        
        list_employees = raw_data.split("|")
        for i in range(len(list_employees)):
            info = list_employees[i].split(";")
            
            emp_id = info[0].strip().upper()
            emp_name = info[1].strip().title()
            emp_phone_raw = info[2].strip()
            emp_dept = info[3].strip().upper()
            
            clean_phone = emp_phone_raw.replace("-", "")
            
            if clean_phone.isdigit():
                emp_phone_final = "******" + clean_phone[6:]
            else:
                emp_phone_final = "Invalid Format"
                
            print(f"{emp_id:<10}{emp_name:<20}{emp_phone_final:<18}{emp_dept:<10}")
        print("="*70)
        
    elif choice == '3':
        print("--- TÌM KIẾM NHÂN VIÊN ---")
        id_search = input("Nhập mã nhân viên cần tìm (Ví dụ: emp-002): ")
        id_search_clean = id_search.strip().upper()
        
        is_found = False
        list_employees = raw_data.split("|")
        
        for i in range(len(list_employees)):
            info = list_employees[i].split(";")
            current_id = info[0].strip().upper()
            
            if current_id == id_search_clean:
                emp_name = info[1].strip().title()
                emp_phone_raw = info[2].strip()
                emp_dept = info[3].strip().upper()
                
                clean_phone = emp_phone_raw.replace("-", "")
                if clean_phone.isdigit():
                    emp_phone_final = "******" + clean_phone[6:]
                else:
                    emp_phone_final = "Invalid Format"
                
                print("\n[THÔNG TIN NHÂN VIÊN ĐƯỢC TÌM THẤY]")
                print(f"- Mã ID     : {current_id}")
                print(f"- Họ và tên : {emp_name}")
                print(f"- Số ĐT     : {emp_phone_final}")
                print(f"- Phòng ban : {emp_dept}")
                print("------------------------------------")
                is_found = True
                break 
                
        if is_found == False:
            print("Không tìm thấy nhân viên")
            
    elif choice == '4':
        print("Thoát chương trình")
        break
        
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")