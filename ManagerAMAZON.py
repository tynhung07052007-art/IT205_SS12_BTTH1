cart_items = [
    {
        "id": "P001",
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon",
        "number": 2,
        "price": 150000
    }
]

while True:
    print("""
SHOPEE CART MANAGEMENT SYSTEM
1. Xem chi tiết giỏ hàng & Tính tổng tiền
2. Thêm Sản phẩm mới / Cộng dồn số lượng
3. Cập nhật số lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
""")

    choice = input("Mời bạn chọn chức năng (1-5): ")

    match choice:
        case "1":
            total_items = 0
            total_bill = 0

            print("--- CHI TIẾT GIỎ HÀNG ---")
            print(f"{"STT":<5} {"Mã SP":<10} {"Tên Sản Phẩm":<25} {"SL":<5} {"Đơn Giá":<15} {"Thành Tiền":<15}")
            for i in range(len(cart_items)):
                amount = cart_items[i]["number"] * cart_items[i]["price"]
                print(f"{i + 1:<5} {cart_items[i]["id"]:<10} {cart_items[i]["name"]:<25} {cart_items[i]["number"]:<5} {cart_items[i]["price"]:<15} {amount:<15}")
                total_items += cart_items[i]["number"]
                total_bill += amount
            print(f"=> Tổng số lượng sản phẩm trong giỏ: {total_items}")
            print(f"=> TỔNG TIỀN THANH TOÁN: {total_bill}")

        case "2":
            product_id = input("Nhập mã sản phẩm: ")
            product_name = input("Nhập tên sản phẩm: ")
            while True:
                product_count = input("Nhập số lượng: ")
                if product_count.isdigit():
                    product_count = int(product_count)
                    break
                print("Số lượng không hợp lệ")

            while True:
                product_price = input("Nhập đơn giá: ")
                if product_price.isdigit():
                    product_price = int(product_price)
                    break
                print("Đơn giá không hợp lệ")
            found = False
            for i in range(len(cart_items)):
                if product_id == cart_items[i]["id"]:
                    cart_items[i]["number"] += product_count
                    found = True
                    break
            if found == False:
                cart_items.append({
                    "id": product_id,
                    "name": product_name,
                    "number": product_count,
                    "price": product_price
                })

        case "3":
            product_id = input("Nhập mã sản phẩm: ")
            while True:
                product_count = input("Nhập số lượng mới: ")
                if product_count.isdigit() and int(product_count) > 0:
                    product_count = int(product_count)
                    break
                print("Số lượng không hợp lệ")
            found = False
            for i in range(len(cart_items)):
                if product_id == cart_items[i]["id"]:
                    cart_items[i]["number"] = product_count
                    found = True
                    break
            if found == False:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        case "4":
            product_id = input("Nhập mã sản phẩm: ")
            found = False
            for i in range(len(cart_items)):
                if product_id == cart_items[i]["id"]:
                    del cart_items[i]
                    found = True
                    break
            if found == False:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        case "5":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ!")