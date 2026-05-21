#  phân tích input 
# số phòng số hàng ghế số cột ghế kiểu dữ liệu int 
# output hiển thị các lỗi hoặc hiển thị kết quả đúng
so_phong = int(input("nhập số lượng phòng"))
if so_phong <= 0 :
    print("số lượng phòng học không hợp lệ !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
else :
    for i in range(1,so_phong + 1) :
        print(f"Phòng số {i}")
        so_hang = int(input("nhập vào số lượng hàng ghế"))
        if so_hang <= 0 :
            print("dữ liệu phòng học không hợp lệ")
            continue
        so_ghe = int(input("nhập vào số lượng ghế mỗi hàng"))
        if so_ghe <=0 :
            print("dữ liệu không hợp lệ")
            continue
        if so_ghe > 10 or so_ghe > 10 :
            print("phòng quá lớn")
            break

        print("--------------- sơ đồ ---------------")
        for i in range (so_hang) :
            for j in range (so_ghe) :
                print("*" , end =" ")
            print()