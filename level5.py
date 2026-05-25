"""
    1.Phân tích Input/Output:
        + Input:
            - Dữ liệu gốc: Kiểu dữ liệu string
            - Lựa chọn menu: Kiểu dữ liệu string
            - Tìm kiếm: Kiểu dữ liệu string
        + Output:
            - Chức năng 1: In trực tiếp
            - Chức năng 2: bảng + tổng kết
            - Chức năng 3: thông tin sản phẩm hoặc thông báo
            - Chức năng 4: Thông báo thoát
    2.Đề xuất giải pháp:
        Bước 1: Xử lý dữ liệu gốc
            + Tách chuỗi raw_batch bằng split(';') → danh sách raw_products
            + Với mỗi raw_product:
                - Xóa khoảng trắng thừa: product = raw_product.strip().upper()
                - Tách tiếp bằng split('-') => nhận được 4 phần: [loai, quoc_gia, nam, serial]
                - Chuyển năm nam (dạng 2 số) thành '20' + nam 
                - Kiểm tra serial có toàn chữ số không: serial.isdigit()
                    Nếu có => trạng thái "Pass", đồng thời tăng biến đếm
                    Nếu không => trạng thái "Lỗi Serial - Reject"
            + Lưu tất cả thông tin vào danh sách products
        Bước 2: Vòng lặp menu chính
            + Sử dụng while True.
            + Hiển thị menu
            + Xử lý:
                - Chức năng 1: in raw_batch.
                - Chức năng 2: duyệt products, in bảng với f-string căn lề, sau đó in tổng kết
                - Chức năng 3: nhập tail_input, loại bỏ khoảng trắng (strip()), tìm sản phẩm. Nếu tìm thấy in thông tin, nếu không in thông báo.
                - Chức năng 4: in thông báo thoát và break.
                - Ngoài 1-4: in "Chức năng không tồn tại, vui lòng nhập số từ 1-4!"
    3.Thiết kế thuật toán:
        BEGIN
            raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "
            
            raw_list = raw_batch.split(";")
            products = []     
            valid_count = 0
            total = 0
            
            FOR EACH raw_product IN raw_list:
                product = raw_product.strip().upper()
                parts = product.split("-")
                IF length(parts) != 4:
                    CONTINUE  
                END IF
                loai = parts[0]
                xuat_xu = parts[1]
                nam_2so = parts[2]
                serial = parts[3]
                
                nam_sx = "20" + nam_2so   
                
                IF serial.isdigit():
                    trang_thai = "Pass"
                    valid_count = valid_count + 1
                ELSE:
                    trang_thai = "Lỗi Serial - Reject"
                END IF
                
                products.append( [product, loai, xuat_xu, nam_sx, serial, trang_thai] )
                total = total + 1
            END FOR
            
            WHILE True:
                PRINT menu
                choice = INPUT().strip()
                
                IF choice == "1":
                    PRINT raw_batch
                ELSE IF choice == "2":
                    PRINT bảng tiêu đề
                    FOR EACH p IN products:
                        PRINT f"{p[0]:<20} {p[2]:<8} {p[3]:<6} {p[4]:<8} {p[5]}"
                    PRINT "Đã giải mã thành công", valid_count, "sản phẩm hợp lệ / Tổng số", total, "sản phẩm."
                ELSE IF choice == "3":
                    tail = INPUT("Nhập 2 số cuối của Serial: ").strip()
                    found = False
                    FOR EACH p IN products:
                        IF p[4][-2:] == tail:
                            PRINT "Mã SP:", p[0], "| Serial:", p[4], "| Xuất xứ:", p[2]
                            found = True
                    IF NOT found:
                        PRINT "Không tìm thấy sản phẩm phù hợp"
                ELSE IF choice == "4":
                    PRINT "Đóng ca kiểm kho. Chào tạo biệt!"
                    BREAK
                ELSE:
                    PRINT "Chức năng không tồn tại, vui lòng nhập số từ 1-4!"
                END IF
            END WHILE
        END
"""
#Code:
raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "

#Tách các sản phẩm bằng dấu ;
raw_products = raw_batch.split(";")

products = []     
valid_count = 0
total = 0

for raw_item in raw_products:
    product = raw_item.strip().upper()
    
    #Tách các thành phần bởi dấu -
    parts = product.split("-")
    
    #Chỉ xử lý nếu có đúng 4 phần
    if len(parts) != 4:
        continue
    
    product_type = parts[0]        
    origin = parts[1]           
    year_short = parts[2]     
    serial = parts[3]             
    
    #Chuyển năm: 23 => 2023
    year_full = "20" + year_short
    
    #Kiểm tra serial hợp lệ 
    if serial.isdigit():
        status = "Pass"
        valid_count += 1
    else:
        status = "Lỗi Serial - Reject"
    
    #Lưu thông tin
    products.append([product, product_type, origin, year_full, serial, status])
    total += 1

#MENU CHÍNH
while True:
    print("\n===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====")
    print("1. Hiển thị chuỗi mã vạch gốc")
    print("2. Giải mã, làm sạch và in báo cáo kiểm kê")
    print("3. Tra cứu nhanh theo đuôi Serial")
    print("4. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    #Hiển thị dữ liệu gốc
    if choice == "1":
        print("\n--- DỮ LIỆU MÃ VẠCH GỐC ---")
        print(raw_batch)
    #In báo cáo kiểm kê
    elif choice == "2":
        print("\n--- BÁO CÁO KIỂM KÊ ---")
        print(f"{'MÃ SP':<20} {'XUẤT XỨ':<8} {'NĂM SX':<6} {'SERIAL':<8} {'TRẠNG THÁI'}")
        print("-" * 65)
        for p in products:
            print(f"{p[0]:<20} {p[2]:<8} {p[3]:<6} {p[4]:<8} {p[5]}")
        print(f"\nĐã giải mã thành công {valid_count} sản phẩm hợp lệ / Tổng số {total} sản phẩm.")
    #Tra cứu theo đuôi Serial
    elif choice == "3":
        #tự động xóa khoảng trắng thừa
        tail = input("\nNhập 2 số cuối của Serial: ").strip()
        found = False
        for p in products:
            #Lấy 2 ký tự cuối của serial
            if p[4][-2:] == tail:
                print("\n--- SẢN PHẨM ĐƯỢC TÌM THẤY ---")
                print(f"Mã SP   : {p[0]}")
                print(f"Serial  : {p[4]}")
                print(f"Xuất xứ : {p[2]}")
                print(f"Năm SX  : {p[3]}")
                print(f"Trạng thái: {p[5]}")
                found = True
        if not found:
            print("Không tìm thấy sản phẩm phù hợp")
    
    #Thoát
    elif choice == "4":
        print("Đóng ca kiểm kho. Chào tạo biệt!")
        break
    else:
        print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")