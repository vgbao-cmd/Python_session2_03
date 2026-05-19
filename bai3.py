name = input ('mời nhập tên bênh nhân :')
age = int (input('mời nhập tuổi bệnh nhân :'))

if age > 0 and age <= 6 :
    print("ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.")
elif age >6 and age <=79 :
    print("KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.")
elif age >=80 and age <=150:
    print("ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.")
else :
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
    
'''
    input: name , age
    output: name,age, ket qua phan luong
    
    dieu kien phan luong 
    Nếu bệnh nhân dưới 6 tuổi: Xếp loại "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
    Nếu bệnh nhân từ 80 tuổi trở lên: Xếp loại "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
    Các trường hợp còn lại (từ 6 đến 79 tuổi): Xếp loại "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."
'''
