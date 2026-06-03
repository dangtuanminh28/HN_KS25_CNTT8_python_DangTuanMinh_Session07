raw_input = " nGuyen vaN aN ; 2004 "

while True :
    print("""
    ===== HỆ THỐNG XỬ LÝ THÀNH VIÊN ======
    1. Hiển thị chuỗi dữ liệu gốc
    2. Chuẩn hóa họ tên và tính tuổi
    3. Tạo mã ID và Email tự động
    4. Thoát chương trình
    ======================================
    """)

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    user_arr = raw_input.split(";") # (nGuyen vaN aN, 2004 )
    year = user_arr[1].strip()

    if choice == '1' :
        print("Chuỗi dữ liệu gốc hiện tại: \n")
        print(f"{raw_input}")
    elif choice == '2':
         user_arr = raw_input.split(";")
         name = user_arr[0].strip().title()
         age = 2026 - int(year)

         print(f"""
        [KẾT QUẢ CHUẨN HÓA DỮ LIỆU]:
        - Họ và tên: {name}
        - Tuổi hiện tại: {age} tuổi
        """)
    elif choice == '3':
        # Họ tên
        name = user_arr[0].strip().title() # (Nguyen Van An)
        name_arr = name.split(" ")
        last_name = name_arr[-1].upper()

        # Mã ID
        last_year = year[2:]
        id = last_name + last_year

        #Tạo email
        first_name = name_arr[0]
        char_first_name = first_name[0].lower()
        second_name = name_arr[1]
        char_second_name = second_name[0].lower()

        email = f"{char_first_name}{char_second_name}{last_name.lower()}@company.com"
        print(f"""
        ===============================
              THẺ THÀNH VIÊN MỚI 
        ===============================
        Họ và tên       :  {name}
        Mã ID           :  {id}
        Email           :  {email}
        ===============================
        """)


    elif choice == '4':
        print("Chương trình đã dừng!")
        break

    else :
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")