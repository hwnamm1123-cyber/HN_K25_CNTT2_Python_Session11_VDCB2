# thông tin sản phẩm ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# lấy mã nhân viên
employee_id = employee["employee_id"]

# lấy họ tên nhân viên
employee_name = employee['full_name']

# cập nhât trạng thái sinh viên
employee["status"] = 'official'

# thêm lương cơ bản
employee['base_salary'] = 15000000

# xóa phòng ban
del employee['department']

# employee.pop('department')

# hiển thị
print("Mã nhân viên: ", employee_id)
print("Họ tên nhân viên: ", employee_name)
print("Thông tin nhân viên sau xử lý:", employee)