blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]


def find_bag_index(inventory, bag_id):
    """
    Tìm vị trí index của túi máu trong kho bằng Mã túi máu.
    Trả về index từ 0 đến n-1 nếu thấy, ngược lại trả về -1.
    """
    cleaned_id = bag_id.strip().upper()
    for index, record in enumerate(inventory):
        # Dùng cặp (cleaned_id + "-") để đảm bảo khớp chuẩn xác mã túi ở đầu chuỗi
        if record.startswith(cleaned_id + "-"):
            return index
    return -1


def display_inventory(inventory):
    """Chức năng 1: Xem danh sách túi máu trong kho & tính tổng thể tích"""
    print("\n--- DANH SÁCH KHO MÁU ---")
    
    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    # In tiêu đề bảng căn lề theo chuẩn Console
    print(f"{'Mã Túi':<7} | {'Người Hiến':<16} | {'Nhóm Máu':<8} | {'Thể Tích':<8} | Ngày Hết Hạn")
    print("-" * 62)
    
    total_volume = 0
    for record in inventory:
        # Bóc tách chuỗi dữ liệu bằng phương thức .split()
        parts = record.split("-")
        bag_id = parts[0]
        donor_name = parts[1]
        blood_type = parts[2]
        volume = int(parts[3])
        expiry_date = parts[4]
        
        # Cộng dồn tổng thể tích máu
        total_volume += volume
        
        # Hiển thị thông tin từng dòng
        print(f"{bag_id:<7} | {donor_name:<16} | {blood_type:<8} | {volume} ml   | {expiry_date}")
        
    print("-" * 62)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


def add_blood_bag(inventory):
    """Chức năng 2: Nhập túi máu mới vào kho (Validate dữ liệu nghiêm ngặt)"""
    print("\n--- NHẬP TÚI MÁU MỚI ---")
    
    # 1. Nhập và kiểm tra Mã túi máu
    raw_id = input("Nhập mã túi máu mới: ").strip()
    if not raw_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return
    
    final_id = raw_id.upper()
    if find_bag_index(inventory, final_id) != -1:
        print(f"\nLỗi: Mã túi máu {final_id} đã tồn tại! Vui lòng nhập mã khác.")
        return

    # 2. Nhập và kiểm tra Tên người hiến
    raw_name = input("Nhập tên người hiến: ").strip()
    if not raw_name:
        print("\nLỗi: Tên người hiến không được để trống!")
        return
    final_name = raw_name.title()

    # 3. Nhập Nhóm máu
    raw_blood_type = input("Nhập nhóm máu: ").strip()
    final_blood_type = raw_blood_type.upper()

    # 4. Nhập và kiểm tra Thể tích (Bẫy định dạng số và giá trị > 0)
    raw_volume = input("Nhập thể tích (ml): ").strip()
    if not raw_volume.isdigit() or int(raw_volume) <= 0:
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return
    final_volume = raw_volume  # Giữ nguyên chuỗi số sau khi validate thành công

    # 5. Nhập Ngày hết hạn
    final_expiry = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    # Khởi tạo danh bạ dữ liệu, dùng .join() để nối chuỗi theo đúng format của hệ thống
    new_bag_data = [final_id, final_name, final_blood_type, final_volume, final_expiry]
    new_record = "-".join(new_bag_data)
    
    # Thêm vào kho lưu trữ
    inventory.append(new_record)
    print(f"\nThành công: Đã nhập túi máu {final_id} vào kho!")


def update_expiry(inventory):
    """Chức năng 3: Gia hạn ngày hết hạn (Xử lý tính bất biến của String)"""
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    
    raw_id = input("Nhập mã túi máu cần cập nhật: ").strip()
    if not raw_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return
        
    index = find_bag_index(inventory, raw_id)
    if index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {raw_id.upper()} trong kho!")
        return
        
    new_expiry = input("Nhập ngày hết hạn mới: ").strip()
    
    # Kỹ thuật bóc tách và sửa đổi chuỗi bất biến (Immutable String):
    # Bước a: Tách chuỗi cũ thành List tạm
    parts = inventory[index].split("-")
    
    # Bước b: Thay đổi ngày hết hạn ở vị trí phần tử cuối cùng (index 4)
    parts[4] = new_expiry
    
    # Bước c: Ghép lại thành chuỗi mới bằng .join() và gán đè lại vị trí cũ trong list
    inventory[index] = "-".join(parts)
    print(f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {parts[0]}!")


def remove_blood_bag(inventory):
    """Chức năng 4: Xuất / Hủy túi máu khỏi hệ thống lưu trữ"""
    print("\n--- XUẤT / HỦY TÚI MÁU ---")
    
    raw_id = input("Nhập mã túi máu cần xuất/hủy: ").strip()
    if not raw_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return
        
    index = find_bag_index(inventory, raw_id)
    if index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {raw_id.upper()} trong kho!")
        return
        
    # Lấy thông tin mã túi chuẩn hóa trước khi xóa để in thông báo rõ ràng
    target_id = inventory[index].split("-")[0]
    
    # Xóa bản ghi ra khỏi mảng bằng phương thức .pop() dựa vào vị trí index
    inventory.pop(index)
    print(f"\nThành công: Đã xuất túi máu {target_id} khỏi kho!")


def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình")
        print("========================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            display_inventory(blood_inventory)
        elif choice == "2":
            add_blood_bag(blood_inventory)
        elif choice == "3":
            update_expiry(blood_inventory)
        elif choice == "4":
            remove_blood_bag(blood_inventory)
        elif choice == "5":
            print("\nCảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


if __name__ == "__main__":
    main()