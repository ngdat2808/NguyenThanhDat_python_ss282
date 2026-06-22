class Product:
    def __init__(self, id, name, price, quantity_sold, discount):
        self.id = id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount
        self.total_revenue = 0
        self.classify_type = ""

    def calculate_revenue(self):
        revenue = self.price * self.quantity_sold - self.discount
        if revenue < 0:
            self.total_revenue = 0
        else:
            self.total_revenue = revenue

    def classify_revenue(self):
        if self.total_revenue < 5000000:
            self.classify_type = "Thấp"
        elif self.total_revenue < 20000000:
            self.classify_type = "Trung bình"
        elif self.total_revenue < 50000000:
            self.classify_type = "Khá"
        else:
            self.classify_type = "Cao"


class ProductManager:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def show_all(self):
        if not self.products:
            print("Danh sách trống!")
            return
        else:
            print("-" * 110)
            print(
                f"{'Mã SP':<10} | {'Tên sản phẩm':<25} | {'Giá bán':<12} | {'Số lượng':<8} | {'Giảm giá':<12} | {'Tổng doanh thu':<15} | {'Loại DT'}"
            )
            print("-" * 110)
            for p in self.products:
                print(
                    f"{p.id:<10} | {p.name:<25} | {p.price:<12,.0f} | {p.quantity_sold:<8} | {p.discount:<12,.0f} | {p.total_revenue:<15,.0f} | {p.classify_type}"
                )
            print("-" * 110)

    def update_product(self, id, new_name, new_price, new_quantity, new_discount):
        for p in self.products:
            if id.strip().lower() == p.id.strip().lower():
                p.name = new_name
                p.price = new_price
                p.quantity_sold = new_quantity
                p.discount = new_discount
                p.calculate_revenue()
                p.classify_revenue()
                return True
        return False

    def delete_product(self, id):
        for p in self.products:
            if id.strip().lower() == p.id.strip().lower():
                self.products.remove(p)
                return True
        return False

    def search_product(self, keyword):
        print("-" * 110)
        print(
            f"{'Mã SP':<10} | {'Tên sản phẩm':<25} | {'Giá bán':<12} | {'Số lượng':<8} | {'Giảm giá':<12} | {'Tổng doanh thu':<15} | {'Loại DT'}"
        )
        print("-" * 110)
        for p in self.products:
            if keyword.strip().lower() in p.name.strip().lower():
                print(
                    f"{p.id:<10} | {p.name:<25} | {p.price:<12,.0f} | {p.quantity_sold:<8} | {p.discount:<12,.0f} | {p.total_revenue:<15,.0f} | {p.classify_type}"
                )
                print("-" * 110)
        if not keyword:
            print("Không tìm thấy từ khóa Sản phầm bạn muốn tìm!")

    def statistics(self):
        if not self.products:
            print("Chưa có dữ liệu để thống kê!")
            return

        so_luong_thap = 0
        so_luong_trung_binh = 0
        so_luong_kha = 0
        so_luong_cao = 0

        for p in self.products:
            if p.classify_type == "Thấp":
                so_luong_thap += 1
            elif p.classify_type == "Trung bình":
                so_luong_trung_binh += 1
            elif p.classify_type == "Khá":
                so_luong_kha += 1
            elif p.classify_type == "Cao":
                so_luong_cao += 1

        print("-" * 40)
        print(f"{'Phân loại doanh thu':<25} | {'Số lượng sản phẩm'}")
        print("-" * 40)
        print(f"{'Thấp':<25} | {so_luong_thap}")
        print(f"{'Trung bình':<25} | {so_luong_trung_binh}")
        print(f"{'Khá':<25} | {so_luong_kha}")
        print(f"{'Cao':<25} | {so_luong_cao}")
        print("-" * 40)





# Case 2
def validate_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Giá trị phải >0!")
            else:
                return value
        except ValueError:
            print("Giá trị nhập không hợp lệ!")


def validate_quantity(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value <= 0 or value > 100000:
                print("Số lượng phải là số nguyên (1-10,000)!")
            else:
                return value
        except ValueError:
            print("Giá trị nhập không hợp lệ!")

product_list = [
    Product("SP001", "Laptop Dell", 15000000, 3, 2000000),
    Product("SP002", "Chuột Logitech", 350000, 20, 500000),
    Product("SP003", "Bàn phím cơ AKKO", 1200000, 10, 1000000),
    Product("SP004", "Màn hình Samsung", 4500000, 5, 0),
    Product("SP005", "Tai nghe Sony", 2500000, 1, 0),
]

def add_product_list(manager):
    id = input("Nhập Mã sản phẩm: ").strip().upper()
    while id == "":
        id = input("Mã SP không được để trống! Vui lòng nhập lại: ").strip().upper()

    for emp in manager.products:
        if id == emp.id.strip().upper():
            print("MÃ này đã tồn tại!")
            return
    
    name = input("Nhập tên sản phẩm: ").strip().title()
    while name == '':
        name = input("Tên không được để trống! Vui lòng nhập Tên: ").strip().title()

    price = validate_number("Nhập Giá tiền: ")
    quantity_sold = validate_quantity("Nhập số lượng: ")
    discount = validate_number("Nhập số tiền Giảm giá: ")

    new_product = Product(id, name, price, quantity_sold, discount)

    new_product.calculate_revenue()
    new_product.classify_revenue()

    manager.products.append(new_product)
    print("Thêm thành công SP!")




def update_product_list(manager):
    id = input("Nhập Mã SP cần UPDATE: ").strip().upper()

    while id == "":
        id = input("MÃ SP không được để trống! Vui lòng nhập lại: ").strip().upper()

    found = False
    for product in manager.products:
        if id == product.id.strip().upper():
            found = True
            name = input("Nhập tên SP: ").strip().title()
            while name == "":
                name = input("Tên không được để trống! Vui lòng nhập lại: ").strip().title()

            price = validate_number("Nhập Giá bán: ")
            quantity_sold = validate_quantity("Nhập số lượng đã bán: ")
            discount = validate_number("Nhập Giảm giá: ")

            manager.update_product(id, name, price, quantity_sold, discount)
            print(f"Update thành công SP MÃ {id}")
            return
    if not found:
        print(f"Không tìm thấy Mã SP {id}")



def delete_product_list(manager):
    id = input("Nhập Mã SP cần UPDATE: ").strip().upper()

    while id == "":
        id = input("MÃ SP không được để trống! Vui lòng nhập lại: ").strip().upper()

    found = False
    for product in manager.products:
        if id == product.id.strip().upper():
            found = True
            manager.products.remove(product)
            print(f"Xóa thành công SP có Mã {id}")
            return
    if not found:
        print(f"Không tìm thấy Mã SP {id}")




def main():
    manager = ProductManager()

    for p in product_list:
        p.calculate_revenue()
        p.classify_revenue()
        manager.add_product(p)

    while True:
        choice = input("""
================ MENU ================
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật sản phẩm
4. Xóa sản phẩm
5. Tìm kiếm sản phẩm
6. Thống kê doanh thu
7. Thoát
=====================================
Nhập lựa chọn của bạn:""")
        match choice:
            case "1":
                manager.show_all()
            case "2":
                add_product_list(manager)
            case '3':
                update_product_list(manager)
            case '4':
                delete_product_list(manager)
            case '5':
                search = input("Nhập từ khóa tìm kiếm: ").upper().strip()
                manager.search_product(search)
            case "6":
                manager.statistics()
            case "7":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng nhập từ (1-7):")


if __name__ == "__main__":
    main()



