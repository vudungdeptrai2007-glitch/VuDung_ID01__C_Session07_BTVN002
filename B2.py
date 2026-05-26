# transaction.strip() không làm thay đổi trực tiếp chuỗi ban đầu do tính bất biến của chuỗi trong python
# Chuỗi dao dịch thực tế cần được phân tách bằng ký tự |
# parts = transaction.split("-") là sai vì nó ko lấy được phần chuỗi cần thiết với Output được đưa ra
# Cần strip() từng phần sau khi split() vì sau khi cắt các chuỗi này vẫn còn các khoảng trắng đầu cuối không cần thiết
# Vì muốn hiển thị "," sau 000 cần đứng định dạng int mới có thể thực hiện được

transaction =" nguyEN vAn a | PYTHON-01 | 15000000 | paid "

student_name = transaction.split("|")[0].strip().title()
course_code = transaction.split("|")[1].strip()
amount = int(transaction.split("|")[2].strip())
status = transaction.split("|")[3].strip().upper()

print( "Học viên:", student_name)
print( "Khóa học:", course_code)
print(f"So tiên: {amount:,} VND")
print( "Trạng thái:", status)