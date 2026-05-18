import random

print(" --- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ---")

name_patient = input("Nhập tên bệnh nhân: ")
gender = input("Nhập giới tính: ")

year_birth = int(input("Nhập năm sinh: "))

phone = input("Nhập số điện thoại: ")
email = input("Nhập email: ")

symptom = input("Nhập triệu chứng ban đầu: ")

medical_fee = float(input("Nhập chi phí khám: "))

patient_id = "BN" + str(year_birth) + str(random.randint(100, 999))

print(" --- THẺ BỆNH NHÂN --- ")

print("Mã BN     :", patient_id)
print("Tên       :", name_patient, type(name_patient))
print("Giới tính :", gender, type(gender))
print("Năm sinh  :", year_birth, type(year_birth))
print("Điện thoại:", phone, type(phone))
print("Email     :", email, type(email))
print("Triệu chứng:", symptom, type(symptom))
print("Chi phí   :", medical_fee, "VND", type(medical_fee))