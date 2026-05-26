
#input : dữ liệu int
#output : thông báo str

# có 2 GP để tạo vòng lặp bắt nhập lại là for và while
    #dung for: vì đây là vòng lặp ko biết trc số lần nên dùng for ko phù hợp 
    #dung while : phù hợp , dễ hiểu
    
    
#c2: dung vong lap while

print("--BANG NHAP THONG TIN--")

while True:
    employee_number = int(input("Nhập số lượng nhân viên mới !"))
    if (employee_number <= 0):
        print("[Lỗi] - số lượng không hợp lệ ! vui lòng nhập 1 con số lớn hơn 0")
    else:
        print("[THANH CONG !]")
        break
    
