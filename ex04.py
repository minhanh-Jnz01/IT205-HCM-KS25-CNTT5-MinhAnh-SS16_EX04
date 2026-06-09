'''
Phân tích Input/Output cho từng hàm

Hàm find_patient_index(records, patient_id)
Input:
records (list): Danh sách hồ sơ bệnh nhân.
patient_id (str): Mã bệnh nhân cần tìm.

Output:
int
Trả về vị trí index nếu tìm thấy.
Trả về -1 nếu không tìm thấy.

Hàm display_records()
Input: Không có.

Output:
None

Xử lý:
Kiểm tra danh sách có rỗng không.
Nếu rỗng thì thông báo.
Nếu có dữ liệu thì tách chuỗi bằng split("-") và hiển thị.

Hàm add_patient()
Input:
Dữ liệu nhập từ bàn phím.

Output:
None

Xử lý:
Nhập mã bệnh nhân.
Kiểm tra trùng mã.
Nhập tên bệnh nhân.
Thay dấu - bằng khoảng trắng.
Chuẩn hóa tên bằng title().
Nhập năm sinh.
Kiểm tra năm sinh bằng isdigit().
Kiểm tra khoảng từ 1900 đến năm hiện tại.
Nhập chẩn đoán.
Thay dấu - bằng khoảng trắng.
Chuẩn hóa bằng capitalize().
Ghép dữ liệu bằng join().
Thêm vào danh sách bằng append().

Hàm update_diagnosis()
Input:
Dữ liệu nhập từ bàn phím.

Output:
None

Xử lý:
Nhập mã bệnh nhân.
Tìm vị trí bằng find_patient_index().
Nếu không tìm thấy thì báo lỗi.
Nếu tìm thấy:
Tách chuỗi thành list.
Nhập chẩn đoán mới.
Chuẩn hóa dữ liệu.
Cập nhật phần tử cuối.
Ghép lại thành chuỗi mới.
Gán lại vào danh sách.

Hàm generate_age_report()
Input:
Không có.

Output:
None

Xử lý:
Duyệt danh sách hồ sơ.
Lấy năm sinh.
Tính tuổi.
Phân loại:
Tuổi < 16 -> Trẻ em.
16 <= Tuổi <= 60 -> Trưởng thành.
Tuổi > 60 -> Người cao tuổi.
In kết quả thống kê.
'''

from datetime import datetime

patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

CURRENT_YEAR = datetime.now().year

def find_patient_index(records, patient_id):
    """Tìm vị trí bệnh nhân theo mã."""

    patient_id = patient_id.strip().upper()

    for index in range(len(records)):
        patient = records[index].split("-")

        if patient[0] == patient_id:
            return index

    return -1

def display_records():
    """Hiển thị danh sách hồ sơ bệnh nhân."""

    if len(patient_records) == 0:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return

    print("------------- DANH SÁCH BỆNH NHÂN ---------------------------------------")

    stt = 1

    for record in patient_records:
        patient = record.split("-")

        print(
            f"{stt}. [{patient[0]}] {patient[1]:<20} | "
            f"Năm sinh: {patient[2]} | "
            f"Chẩn đoán: {patient[3]}"
        )

        stt += 1

    print("--------------------------------------------------------------------------")

def add_patient():
    """Thêm hồ sơ bệnh nhân mới."""

    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if find_patient_index(patient_records, patient_id) != -1:
        print("\nMã bệnh nhân đã tồn tại!")
        return

    patient_name = input("Nhập tên bệnh nhân: ")
    patient_name = patient_name.replace("-", " ")
    patient_name = " ".join(patient_name.split()).title()

    while True:
        birth_year = input("Nhập năm sinh: ").strip()

        if not birth_year.isdigit():
            print("\nNăm sinh không hợp lệ, vui lòng nhập lại!")
            continue

        birth_year = int(birth_year)

        if birth_year < 1900 or birth_year > CURRENT_YEAR:
            print("\nNăm sinh không hợp lệ, vui lòng nhập lại!")
            continue

        break

    diagnosis = input("Nhập chẩn đoán: ")
    diagnosis = diagnosis.replace("-", " ")
    diagnosis = " ".join(diagnosis.split()).capitalize()

    patient = "-".join([
        patient_id,
        patient_name,
        str(birth_year),
        diagnosis
    ])

    patient_records.append(patient)

    print("\nThêm hồ sơ bệnh nhân thành công!")

def update_diagnosis():
    """Cập nhật chẩn đoán bệnh."""

    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")

    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()

    index = find_patient_index(patient_records, patient_id)

    if index == -1:
        print(f"\nKhông tìm thấy bệnh nhân mang mã {patient_id}!")
        return

    patient = patient_records[index].split("-")

    print(f"\nTìm thấy bệnh nhân: {patient[1]}")
    print(f"Chẩn đoán hiện tại: {patient[3]}")

    new_diagnosis = input("Nhập chẩn đoán mới: ")

    new_diagnosis = new_diagnosis.replace("-", " ")
    new_diagnosis = " ".join(new_diagnosis.split()).capitalize()

    patient[3] = new_diagnosis

    patient_records[index] = "-".join(patient)

    print("\nCập nhật chẩn đoán thành công!")

def generate_age_report():
    """Báo cáo phân loại theo độ tuổi."""

    child = 0
    adult = 0
    elderly = 0

    for record in patient_records:
        patient = record.split("-")

        age = CURRENT_YEAR - int(patient[2])

        if age < 16:
            child += 1
        elif age <= 60:
            adult += 1
        else:
            elderly += 1

    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    print(f"Trẻ em: {child} bệnh nhân")
    print(f"Trưởng thành: {adult} bệnh nhân")
    print(f"Người cao tuổi: {elderly} bệnh nhân")
    print("--------------------------------------")

while True:
    print("""
===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====
1. Xem danh sách hồ sơ bệnh án
2. Thêm hồ sơ bệnh nhân mới
3. Cập nhật chẩn đoán theo Mã BN
4. Báo cáo phân loại theo độ tuổi
5. Thoát chương trình
==================================================
""")

    choice = input("Chọn chức năng (1-5): ")

    match choice:
        case "1":
            display_records()

        case "2":
            add_patient()

        case "3":
            update_diagnosis()

        case "4":
            generate_age_report()

        case "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")