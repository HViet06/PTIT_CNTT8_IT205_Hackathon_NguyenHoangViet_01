employee_list = [
    {"id": "NV001", "name": "Nguyen Van A", "luong": 400000, "day_work": 25, "extra_money": 1500000, "total": 11500000, "rank": "kha"}
]

def menu():
    print("1. Hien thi danh sach nhan vien")
    print("2. Them moi nhan vien")
    print("3. Cap nhat luong nhan vien")
    print("4. Tinh tong luong nhan vien")
    print("5. Xoa nhan vien")
    print("6. Tra cuu luong nhan vien")
    print("7. Phan loai nhan vien theo luong")
    print("8. Thoat")

def display_emp():
    if not employee_list:
        print("Danh sach trong")
        return
    print("ID | Ten | Luong co ban | So ngay lam viec | Tien phu cap | Tong thu nhap | Phan loai")
    for emp in employee_list:
        print(emp["id"], emp["name"], emp["luong"], emp["day_work"], emp["extra_money"], emp["total"], emp["rank"])

def tong_thu_nhap(e):
    return (e["luong"] * e["day_work"]) + e["extra_money"]

def delete_employee():
    id = input("Nhap id can xoa: ").strip()
    for e in employee_list:
        if e["id"] == id:
            choice = input("Ban co chac chan xoa nhan vien nay khong (Y/N): ").strip().upper()
            if choice == "Y":
                employee_list.remove(e)
                print("Da xoa nhan vien")
            elif choice == "N":
                return
            else:
                print("Khong hop le")
            return
    print("Khong tim thay nhan vien")

def add_employee():
    id = input("Nhap ID: ").strip()
    if id == "":
        print("ID khong duoc rong")
        return
    name = input("Nhap ten: ").strip()
    try:
        luong = int(input("Nhap luong: "))
        day_work = int(input("Nhap so ngay cong: "))
        extra_money = int(input("Nhap so tien phu cap: "))
    except ValueError:
        print("Phai la so nguyen")
        return
    total = (luong * day_work) + extra_money
    employee_list.append({"id": id, "name": name, "luong": luong, "day_work": day_work, "extra_money": extra_money, "total": total, "rank": ""})
    print("Them nhan vien thanh cong")

def update_salary():
    id = input("Nhap id can cap nhat: ").strip()
    for e in employee_list:
        if e["id"] == id:
            try:
                new_salary = int(input("Nhap luong moi: "))
                new_extra_money = int(input("Nhap luong phu cap moi: "))
                if new_salary <= 0 or new_extra_money < 0:
                    print("Phai lon hon 0")
                    return
                e["luong"] = new_salary
                e["extra_money"] = new_extra_money
                e["total"] = tong_thu_nhap(e)
                print("Cap nhat thanh cong")
                return
            except ValueError:
                print("Phai la so nguyen")
                return
    print("Khong tim thay nhan vien")

def ranking():
    for e in employee_list:
        if e["total"] < 9000000:
            e["rank"] = "Thap"
        elif e["total"] < 15000000:
            e["rank"] = "Trung binh"
        elif e["total"] < 30000000:
            e["rank"] = "Kha"
        else:
            e["rank"] = "Cao"
        print(f"Nhan vien {e['name']} duoc xep loai: {e['rank']}")

while True:
    menu()
    choice = input("Moi ban nhap lua chon: ")
    if choice == "1":
        display_emp()
    elif choice == "2":
        add_employee()
    elif choice == "3":
        update_salary()
    elif choice == "4":
        for e in employee_list:
            print(f"Nhan vien {e['name']} co tong thu nhap: {tong_thu_nhap(e)}")
    elif choice == "5":
        delete_employee()
    elif choice == "6":
        print("1")
    elif choice == "7":
        ranking()
    elif choice == "8":
        print("Thoat chuong trinh")
        break
    else:
        print("Lua chon khong hop le")
