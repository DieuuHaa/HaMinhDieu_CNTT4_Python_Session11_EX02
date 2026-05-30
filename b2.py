# 1
# dictionary employee gồm employee_id, full_name, department, status
# dòng employee_id = employee[0] gây lỗi vì dictionary truy cập bằng key, ko truy vấn bằng index như list
# dictionary truy câpk ptu = key
# muốnlaays mã nvien NV001 viết employee_id = employee["employee_id"]
# full_name = employee["name"] gây lỗi vì ko có key "name"
# lấy đúng họ tên dùng full_name
# employee["employee_status"] = "official" ch cập nhật đung là vì trạng thái trong dictonary là status
# cập nhật trạng thái nvien dùng status
# employee.append("base_salary", 15000000) gây lỗi là vì ko có phương thức append trong dictionary
# muốn thêm p lương cơ bản viết employee["base_salary"] = 15000000
# del employee["team"] gây lỗi là do team ko tồn tại
# muốn xóa thông tin phòng ban viết del employee["department"]

# 2
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}
employee_id = employee["employee_id"]
full_name = employee["full_name"]
employee["status"] = "official"
employee["base_salary"] = 15000000
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)