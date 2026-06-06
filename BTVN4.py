import datetime
patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]
def clean_name(name):
    return name.replace("-", " ").strip().title()

def clean_diagnosis(diag):
    return diag.replace("-", " ").strip().capitalize()

def find_index(records, patient_id):
    patient_id = patient_id.strip().upper()
    for i, rec in enumerate(records):
        if rec.startswith(patient_id):
            return i
    return -1

def display_records(records):
    print("DANH SÁCH BỆNH NHÂN")
    if not records:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return
    for i, rec in enumerate(records):
        parts = rec.split("-")
        print(f"{i+1}. [{parts[0]}] {parts[1]:<18} | Năm sinh: {parts[2]} | Chẩn đoán: {parts[3]}")

def add_patient(records):
    print("THÊM HỒ SƠ BỆNH NHÂN MỚI")
    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()
    if not patient_id:
        print("Mã bệnh nhân không được rỗng!")
        return
    if any(r.startswith(patient_id) for r in records):
        print("Mã bệnh nhân đã tồn tại!")
        return
    name = clean_name(input("Nhập tên bệnh nhân: "))
    year = input("Nhập năm sinh: ").strip()
    diagnosis = clean_diagnosis(input("Nhập chẩn đoán: "))
    if not year.isdigit():
        print("Năm sinh không hợp lệ, vui lòng nhập lại!")
        return
    year = int(year)
    current_year = datetime.datetime.now().year
    if year < 1900 or year > current_year:
        print("Năm sinh không hợp lệ, vui lòng nhập lại!")
        return
    new_record = f"{patient_id}-{name}-{year}-{diagnosis}"
    records.append(new_record)
    print("Thêm hồ sơ bệnh nhân thành công!")
    print(new_record)

def update_diagnosis(records):
    print("CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN")
    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    index = find_index(records, patient_id)
    if index == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {patient_id}!")
        return
    rec = records[index]
    parts = rec.split("-")
    print(f"Tìm thấy bệnh nhân: {parts[1]}")
    print(f"Chẩn đoán hiện tại: {parts[3]}")
    new_diag = clean_diagnosis(input("Nhập chẩn đoán mới: "))
    parts[3] = new_diag
    records[index] = "-".join(parts)
    print("Cập nhật chẩn đoán thành công!")

def generate_age_report(records):
    print("BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI")
    current_year = datetime.datetime.now().year
    child = adult = elderly = 0
    for rec in records:
        parts = rec.split("-")
        year = int(parts[2])
        age = current_year - year
        if age < 16:
            child += 1
        elif age <= 60:
            adult += 1
        else:
            elderly += 1
    print(f"Trẻ em: {child} bệnh nhân")
    print(f"Trưởng thành: {adult} bệnh nhân")
    print(f"Người cao tuổi: {elderly} bệnh nhân")
while True:
    print("""
HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL
1. Xem danh sách hồ sơ bệnh án
2. Thêm hồ sơ bệnh nhân mới
3. Cập nhật chẩn đoán theo Mã BN
4. Báo cáo phân loại theo độ tuổi
5. Thoát chương trình
""")
    choice = input("Chọn chức năng (1-5): ").strip()
    if choice == "1":
        display_records(patient_records)
    elif choice == "2":
        add_patient(patient_records)
    elif choice == "3":
        update_diagnosis(patient_records)
    elif choice == "4":
        generate_age_report(patient_records)
    elif choice == "5":
        print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
        break
    else:
        print("Lựa chọn không hợp lệ!")