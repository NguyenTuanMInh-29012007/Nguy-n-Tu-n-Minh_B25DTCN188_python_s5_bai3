# thiết kế: 
# input: nhập số phòng,  nhập vào số hàng, số cột để xét cho số hàng ghế từng phòng và mỗi hàng có số ghế / hàng
# Lỗi nếu số phòng nhập < 0 cũng không hợp lệ! và dừng chương trình luôn ngay từ đầu
# output: báo lỗi bỏ qua phòng đó hoặc dừng hẳn khi nhập số hàng và số ghế < 0 và > 10 -> vì trong phòng không chưa đủ với số liệu quá lớn 
#  -> thành công thì hiển thị ra danh sách số hàng số ghế dưới dạng (*)

rooms = int(input("Nhập số phòng cần kiểm tra: "))


if rooms <= 0:
    print("Số lượng phòng nhập không hợp lệ!")
else:
    for i in range(1, rooms + 1):

        width = int(input("Nhập số hàng: "))

        chair_numbers = int(input("Nhập số ghế mỗi hàng: "))

        if width <= 0 or chair_numbers <= 0:
            print("Dữ liệu phòng không hợp lệ. Bỏ qua phòng này!")
            continue

        if width > 10 or chair_numbers > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

        for i in range(1, width + 1):
            for j in range(1, chair_numbers + 1):
                print("*", end = "")
            print()