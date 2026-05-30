# main.py - student list manager (basic, no functions, no try/except, in-memory)

students = []  # danh sách sinh viên, mỗi phần tử là dict

while True:
    print("")
    print("--- QUAN LY SINH VIEN ---")
    print("1. Hien thi danh sach")
    print("2. Them moi sinh vien")
    print("3. Cap nhat sinh vien")
    print("4. Xoa sinh vien")
    print("5. Tim kiem sinh vien")
    print("6. Sap xep danh sach")
    print("7. Thong ke diem TB")
    print("8. Liet ke cao nhat/thap nhat")
    print("9. Phan loai hoc luc")
    print("10. Thoat")
    choice = input("Chon (1-10): ").strip()

    if choice == "1":
        if len(students) == 0:
            print("Danh sach rong.")
        else:
            print("{:10} {:30} {:6} {:6} {:6} {:6} {:10}".format("ID","Name","Math","Phys","Chem","Avg","Grade"))
            i = 0
            while i < len(students):
                stu = students[i]
                print("{:10} {:30} {:6.2f} {:6.2f} {:6.2f} {:6.2f} {:10}".format(
                    stu["student_id"], stu["name"][:30], stu["math"], stu["physics"], stu["chemistry"], stu["avg"], stu["grade"]))
                i += 1

    elif choice == "2":
        student_id = input("Nhap Ma SV: ").strip()
        exists = False
        i = 0
        while i < len(students):
            if students[i]["student_id"] == student_id:
                exists = True
                break
            i += 1
        if exists:
            print("Ma SV da ton tai.")
        else:
            name = input("Nhap Ten: ").strip()
            # input math
            while True:
                val = input("Diem Toan (0-10): ").strip()
                ok = True
                if val == "":
                    ok = False
                dot = 0
                j = 0
                while j < len(val) and ok:
                    c = val[j]
                    if c == ".":
                        dot += 1
                        if dot > 1:
                            ok = False
                    elif not c.isdigit():
                        ok = False
                    j += 1
                if not ok:
                    print("Nhap so hop le.")
                    continue
                math = float(val)
                if math < 0 or math > 10:
                    print("Phai trong 0-10.")
                    continue
                break
            # input physics
            while True:
                val = input("Diem Ly (0-10): ").strip()
                ok = True
                if val == "":
                    ok = False
                dot = 0
                j = 0
                while j < len(val) and ok:
                    c = val[j]
                    if c == ".":
                        dot += 1
                        if dot > 1:
                            ok = False
                    elif not c.isdigit():
                        ok = False
                    j += 1
                if not ok:
                    print("Nhap so hop le.")
                    continue
                physics = float(val)
                if physics < 0 or physics > 10:
                    print("Phai trong 0-10.")
                    continue
                break
            # input chemistry
            while True:
                val = input("Diem Hoa (0-10): ").strip()
                ok = True
                if val == "":
                    ok = False
                dot = 0
                j = 0
                while j < len(val) and ok:
                    c = val[j]
                    if c == ".":
                        dot += 1
                        if dot > 1:
                            ok = False
                    elif not c.isdigit():
                        ok = False
                    j += 1
                if not ok:
                    print("Nhap so hop le.")
                    continue
                chemistry = float(val)
                if chemistry < 0 or chemistry > 10:
                    print("Phai trong 0-10.")
                    continue
                break
            avg = round((math + physics + chemistry) / 3, 2)
            if avg < 5.0:
                grade = "Yeu"
            elif avg < 7.0:
                grade = "Trung Binh"
            elif avg < 8.0:
                grade = "Kha"
            else:
                grade = "Gioi"
            record = {"student_id": student_id, "name": name, "math": math, "physics": physics, "chemistry": chemistry, "avg": avg, "grade": grade}
            students.append(record)
            print("Da them sinh vien.")

    elif choice == "3":
        student_id = input("Nhap Ma SV can cap nhat: ").strip()
        index = -1
        i = 0
        while i < len(students):
            if students[i]["student_id"] == student_id:
                index = i
                break
            i += 1
        if index == -1:
            print("Khong tim thay Ma SV.")
        else:
            print("Cap nhat cho:", students[index]["name"])
            # new math
            while True:
                val = input("Diem Toan moi (0-10): ").strip()
                ok = True
                if val == "":
                    ok = False
                dot = 0
                j = 0
                while j < len(val) and ok:
                    c = val[j]
                    if c == ".":
                        dot += 1
                        if dot > 1:
                            ok = False
                    elif not c.isdigit():
                        ok = False
                    j += 1
                if not ok:
                    print("Nhap so hop le.")
                    continue
                math = float(val)
                if math < 0 or math > 10:
                    print("Phai trong 0-10.")
                    continue
                break
            # new physics
            while True:
                val = input("Diem Ly moi (0-10): ").strip()
                ok = True
                if val == "":
                    ok = False
                dot = 0
                j = 0
                while j < len(val) and ok:
                    c = val[j]
                    if c == ".":
                        dot += 1
                        if dot > 1:
                            ok = False
                    elif not c.isdigit():
                        ok = False
                    j += 1
                if not ok:
                    print("Nhap so hop le.")
                    continue
                physics = float(val)
                if physics < 0 or physics > 10:
                    print("Phai trong 0-10.")
                    continue
                break
            # new chemistry
            while True:
                val = input("Diem Hoa moi (0-10): ").strip()
                ok = True
                if val == "":
                    ok = False
                dot = 0
                j = 0
                while j < len(val) and ok:
                    c = val[j]
                    if c == ".":
                        dot += 1
                        if dot > 1:
                            ok = False
                    elif not c.isdigit():
                        ok = False
                    j += 1
                if not ok:
                    print("Nhap so hop le.")
                    continue
                chemistry = float(val)
                if chemistry < 0 or chemistry > 10:
                    print("Phai trong 0-10.")
                    continue
                break
            students[index]["math"] = math
            students[index]["physics"] = physics
            students[index]["chemistry"] = chemistry
            students[index]["avg"] = round((math + physics + chemistry) / 3, 2)
            if students[index]["avg"] < 5.0:
                students[index]["grade"] = "Yeu"
            elif students[index]["avg"] < 7.0:
                students[index]["grade"] = "Trung Binh"
            elif students[index]["avg"] < 8.0:
                students[index]["grade"] = "Kha"
            else:
                students[index]["grade"] = "Gioi"
            print("Da cap nhat.")

    elif choice == "4":
        student_id = input("Nhap Ma SV can xoa: ").strip()
        index = -1
        i = 0
        while i < len(students):
            if students[i]["student_id"] == student_id:
                index = i
                break
            i += 1
        if index == -1:
            print("Khong tim thay Ma SV.")
        else:
            conf = input("Ban co chac muon xoa (y/n)? ").strip().lower()
            if conf == "y":
                j = index
                while j < len(students) - 1:
                    students[j] = students[j + 1]
                    j += 1
                students.pop()
                print("Da xoa.")
            else:
                print("Huy xoa.")

    elif choice == "5":
        print("1. Tim theo Ma SV")
        print("2. Tim theo Ten (gan dung)")
        t = input("Chon 1 hoac 2: ").strip()
        results = []
        if t == "1":
            student_id = input("Nhap Ma SV: ").strip()
            i = 0
            while i < len(students):
                if students[i]["student_id"] == student_id:
                    results.append(students[i])
                i += 1
        else:
            name_key = input("Nhap ten (gan dung): ").strip().lower()
            i = 0
            while i < len(students):
                if name_key in students[i]["name"].lower():
                    results.append(students[i])
                i += 1
        if len(results) == 0:
            print("Khong tim thay ket qua.")
        else:
            print("{:10} {:30} {:6} {:6} {:6} {:6} {:10}".format("ID","Name","Math","Phys","Chem","Avg","Grade"))
            i = 0
            while i < len(results):
                stu = results[i]
                print("{:10} {:30} {:6.2f} {:6.2f} {:6.2f} {:6.2f} {:10}".format(
                    stu["student_id"], stu["name"][:30], stu["math"], stu["physics"], stu["chemistry"], stu["avg"], stu["grade"]))
                i += 1

    elif choice == "6":
        print("1. Sap xep theo TB giam dan")
        print("2. Sap xep theo Ten A-Z")
        c = input("Chon 1 hoac 2: ").strip()
        n = len(students)
        if c == "1":
            i = 0
            while i < n - 1:
                j = 0
                while j < n - 1 - i:
                    if students[j]["avg"] < students[j + 1]["avg"]:
                        tmp = students[j]
                        students[j] = students[j + 1]
                        students[j + 1] = tmp
                    j += 1
                i += 1
        else:
            i = 0
            while i < n - 1:
                j = 0
                while j < n - 1 - i:
                    a = students[j]["name"].lower()
                    b = students[j + 1]["name"].lower()
                    if a > b:
                        tmp = students[j]
                        students[j] = students[j + 1]
                        students[j + 1] = tmp
                    j += 1
                i += 1
        print("Da sap xep.")

    elif choice == "7":
        excellent = 0
        good = 0
        average = 0
        poor = 0
        i = 0
        while i < len(students):
            xl = students[i].get("grade", "")
            if xl == "":
                dtb = students[i].get("avg", 0)
                if dtb < 5.0:
                    xl = "Yeu"
                elif dtb < 7.0:
                    xl = "Trung Binh"
                elif dtb < 8.0:
                    xl = "Kha"
                else:
                    xl = "Gioi"
            if xl == "Gioi":
                excellent += 1
            elif xl == "Kha":
                good += 1
            elif xl == "Trung Binh":
                average += 1
            elif xl == "Yeu":
                poor += 1
            i += 1
        print("Thong ke:")
        print("Gioi      :", excellent)
        print("Kha       :", good)
        print("Trung Binh:", average)
        print("Yeu       :", poor)

    elif choice == "8":
        if len(students) == 0:
            print("Danh sach rong.")
        else:
            max_avg = students[0]["avg"]
            min_avg = students[0]["avg"]
            i = 1
            while i < len(students):
                if students[i]["avg"] > max_avg:
                    max_avg = students[i]["avg"]
                if students[i]["avg"] < min_avg:
                    min_avg = students[i]["avg"]
                i += 1
            print("Diem TB cao nhat:", "{:.2f}".format(max_avg))
            print("{:10} {:30} {:6} {:10}".format("ID","Name","Avg","Grade"))
            i = 0
            while i < len(students):
                if students[i]["avg"] == max_avg:
                    stu = students[i]
                    print("{:10} {:30} {:6.2f} {:10}".format(stu["student_id"], stu["name"][:30], stu["avg"], stu["grade"]))
                i += 1
            print("-" * 40)
            print("Diem TB thap nhat:", "{:.2f}".format(min_avg))
            print("{:10} {:30} {:6} {:10}".format("ID","Name","Avg","Grade"))
            i = 0
            while i < len(students):
                if students[i]["avg"] == min_avg:
                    stu = students[i]
                    print("{:10} {:30} {:6.2f} {:10}".format(stu["student_id"], stu["name"][:30], stu["avg"], stu["grade"]))
                i += 1

    elif choice == "9":
        if len(students) == 0:
            print("Danh sach rong.")
        else:
            print("{:10} {:30} {:6} {:10}".format("ID","Name","Avg","Grade"))
            i = 0
            while i < len(students):
                stu = students[i]
                print("{:10} {:30} {:6.2f} {:10}".format(stu["student_id"], stu["name"][:30], stu["avg"], stu["grade"]))
                i += 1

    elif choice == "10":
        print("Thoat. Du lieu khong duoc luu vao file trong phien ban nay.")
        break

    else:
        print("Lua chon khong hop le.")
