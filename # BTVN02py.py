# Phân tích các lỗi logic trong gốc 
# Lỗi 1 : Gọi transaction.strip 0 có ý nghĩa 
# Vì là bất biến . Lệnh transaction . strip (0) trả về một chuỗi mới đã cắt khoảng trắng nhưng không được gắn lại vào biến transaction . 
# Lỗi 2 : Sai ký tự phân tách trong hàm split ()
# Trong chuỗi gốc , cá thành phần được phân tách bằng dấu gạch đứng (|)
# Lỗi 3: Lỗi tràn chỉ mục danh sách (IndexError)

# Lý do: Vì parts chỉ có 1 phần tử (nằm ở parts[0]), nên khi code gọi đến parts[1], parts[2], và parts[3], Python sẽ lập tức báo lỗi IndexError: list index out of range và dừng chương trình, không thể in ra kết quả.

# Lỗi 4: Chưa làm sạch khoảng trắng của từng thành phần

# Lý do: Giữa các dấu | luôn có khoảng trắng (ví dụ: | PYTHON-01 |). Nếu chỉ cắt chuỗi bằng split("|"), các khoảng trắng này sẽ dính liền vào dữ liệu của course_code, amount, và status.

# Lỗi 5: Chưa định dạng phân tách hàng nghìn cho số tiền

# Lý do: Biến amount hiện tại đang ở dạng chuỗi (str). Muốn hiển thị thành 15,000,000, ta cần chuyển nó về kiểu số nguyên (int) rồi mới dùng định dạng f-string phù hợp.

transaction = "nguyEN vAn a|PYTHON-01 | 15000000|paid"

transaction = transaction.strip()

parts = transaction.split("|")

student_name = parts[0].strip().title()
course_code = parts[1].strip().upper()

amount = int(parts[2].strip())

status = parts[2].strip().upper()

print ("Học viên :",student_name)
print ("Khóa học :",course_code)
print (f"Số tiền:{amount:,} VND")
print ("Trạng thái :",status)
