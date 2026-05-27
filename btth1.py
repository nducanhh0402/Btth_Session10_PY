# Phần 1: Phân tích & Thiết kế giải pháp
# 1. Phân tích Input / Output
# Dữ liệu giỏ hàng cart_items là một List chứa các Sub-list. Mỗi sub-list đại diện cho một sản phẩm và có cấu trúc cố định theo thứ tự: [ID sản phẩm, Tên sản phẩm, Số lượng, Đơn giá].
# Chức năng 1 (Xem chi tiết):
# Input: Danh sách cart_items.
# Output: Bảng thống kê trực quan trên terminal, tổng số lượng (int), tổng tiền thanh toán (int/float).
# Chức năng 2 (Thêm sản phẩm):
# Input: Mã SP (string), Tên SP (string), Số lượng (int), Đơn giá (int).
# Output: Cập nhật cộng dồn số lượng vào sản phẩm cũ nếu trùng Mã SP, hoặc thêm mới một sub-list vào cuối danh sách nếu Mã SP chưa tồn tại.
# Chức năng 3 (Cập nhật số lượng):
# Input: Mã SP cần sửa (string), Số lượng mới (int).
# Output: Thay đổi số lượng của phần tử tương ứng trong cart_items.
# Chức năng 4 (Xóa sản phẩm):
# Input: Mã SP cần xóa (string).
# Output: Loại bỏ hoàn toàn sub-list của sản phẩm đó ra khỏi cart_items.
# Phần 2: Triển khai 
# Khởi tạo dữ liệu mẫu ban đầu theo yêu cầu đề bài
cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("\n" + "="*50)
    print("         SHOPEE CART MANAGEMENT SYSTEM")
    print("="*50)
    print("1. Xem chi tiết giỏ hàng & Tính tổng tiền")
    print("2. Thêm sản phẩm mới / Cộng dồn số lượng")
    print("3. Cập nhật số lượng của một sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")
    print("="*50)
    
    choice = input("Mời bạn chọn chức năng (1-5): ").strip()
    
    if choice not in ['1', '2', '3', '4', '5']:
        print("\n[LỖI] Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 5.")
        continue
        
    if choice == '1':
        if not cart_items:
            print("\n[!] Giỏ hàng hiện đang trống.")
            continue
            
        print("\n" + "—"*31 + " CHI TIẾT GIỎ HÀNG " + "—"*32)
        print(f"{'STT':<5} | {'Mã SP':<7} | {'Tên Sản Phẩm':<25} | {'SL':<4} | {'Đơn Giá':<13} | {'Thành Tiền'}")
        print("—"*82)
        
        total_quantity = 0
        total_amount = 0
        
        for index, item in enumerate(cart_items, start=1):
            sp_id, sp_name, qty, price = item
            subtotal = qty * price
            total_quantity += qty
            total_amount += subtotal
            print(f"{index:<5} | {sp_id:<7} | {sp_name:<25} | {qty:<4} | {price:,.0f}đ{f'':<4} | {subtotal:,.0f}đ")
            
        print("—"*82)
        print(f"⇒ Tổng số lượng sản phẩm trong giỏ: {total_quantity}")
        print(f"⇒ TỔNG TIỀN THANH TOÁN: {total_amount:,.0f}đ")

    elif choice == '2':
        print("\n--- Thêm Sản Phẩm Mới ---")
        sp_id = input("Nhập Mã sản phẩm: ").strip().upper()
        sp_name = input("Nhập Tên sản phẩm: ").strip()
        
        try:
            qty = int(input("Nhập Số lượng: "))
            price = int(input("Nhập Đơn giá: "))
        except ValueError:
            print("\n[LỖI] Số lượng và Đơn giá phải là số nguyên hợp lệ!")
            continue

        if qty <= 0 or price < 0:
            print("\n[LỖI] Hệ thống phải báo lỗi và không thực hiện thao tác.")
            continue
            
        is_duplicated = False
        for item in cart_items:
            if item[0] == sp_id:
                item[2] += qty
                print(f"\n[Thành công] Đã cộng dồn {qty} sản phẩm vào mã '{sp_id}'.")
                is_duplicated = True
                break
                
        if not is_duplicated:
            cart_items.append([sp_id, sp_name, qty, price])
            print(f"\n[Thành công] Đã thêm sản phẩm mới '{sp_id}' vào giỏ hàng.")

    elif choice == '3':
        print("\n--- Cập Nhật Số Lượng ---")
        sp_id = input("Nhập Mã sản phẩm cần thay đổi: ").strip().upper()
        
        found_item = None
        for item in cart_items:
            if item[0] == sp_id:
                found_item = item
                break
                
        if not found_item:
            print("\n[LỖI] Mã sản phẩm không tồn tại trong giỏ hàng.")
            continue
            
        try:
            new_qty = int(input("Nhập Số lượng mới cần thay đổi: "))
        except ValueError:
            print("\n[LỖI] Số lượng phải là số nguyên hợp lệ!")
            continue
            
        if new_qty <= 0:
            print("\n[LỖI] Hệ thống phải báo lỗi và không thực hiện thao tác.")
            continue
            
        found_item[2] = new_qty
        print(f"\n[Thành công] Đã cập nhật số lượng sản phẩm {sp_id} thành {new_qty}.")

    elif choice == '4':
        print("\n--- Xóa Sản Phẩm Khỏi Giỏ Hàng ---")
        sp_id = input("Nhập Mã sản phẩm muốn xóa: ").strip().upper()
        
        is_deleted = False
        for item in cart_items:
            if item[0] == sp_id:
                cart_items.remove(item)
                print(f"\n[Thành công] Đã xóa hoàn toàn sản phẩm {sp_id} khỏi giỏ hàng.")
                is_deleted = True
                break
                
        if not is_deleted:
            print("\n[LỖI] Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == '5':
        print("\nCảm ơn bạn đã sử dụng Shopee Cart Management CLI. Tạm biệt!")
        break