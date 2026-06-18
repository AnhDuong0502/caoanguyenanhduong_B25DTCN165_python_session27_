
from tabulate import tabulate
class Product:
    def __init__(self,id,name,price,quantity,discount):
        self.id=id
        self.name=name
        self.price=price
        self.quantity=quantity
        self.discount=discount
        self.calculate_revenue()
        self.classify_revenue()
    def calculate_revenue(self):
        revenue = (self.price * self.quantity) - self.discount
        if revenue < 0:
            self.total_revenue = 0
        else:
            self.total_revenue = revenue
    def classify_revenue(self):
        revenue=(self.price*self.quantity)-self.discount
        if revenue < 5000000:
            self.revenue_type = "Thấp"
        elif revenue < 20000000:
            self.revenue_type = "Trung Bình"
        elif revenue < 50000000:
            self.revenue_type = "Khá"
        else:
            self.revenue_type = "Cao"

class  ProductManager:
    def __init__(self):
        self.products=[
            Product("SP001","Laptop Dell",15000000,3,2000000),
            Product("SP002","Chuột Logitech",350000,20,500000),
            Product("SP003","Bàn phím cơ AKKO",1200000,10,1000000)

        ]

    def add_product(self):
        while True:
            product_id=input("Nhập mã sản phẩm").strip().upper()
            is_found=False
            if not product_id:
                print("Mã sản phẩm không đc rỗng")
                continue
            for product in self.products:
                if product.id == product_id:
                    is_found=True
                    break 
            if is_found :
                print("Mã sản phẩm không đc trùng")
                continue
            else:
                break
        while True:
            name=input("Nhập tên sản phẩm:").strip()
            if not name:
                print("Tên sản phẩm không được rỗng")
                continue
            else:
                break
        while True:
            try:
                price = int(input("Nhập giá bán: "))
                if price < 0:
                    print("Giá bán phải >= 0")
                    continue
                break
            except ValueError:
                print("Vui lòng nhập số!")
        while True:
            try:
                quantity=int(input("Nhập tên số lượng sản phẩm đã bán:"))
                if quantity<0 or quantity>10000:
                    print("Số lượng đã bán phải là số nguyên từ 0 đến 10,000")
                    continue
                else:
                    break
            except ValueError:
                print("Vui lòng nhập số!")
        while True:
            try:
                discount=int(input("Nhập giảm giá sản phẩm:"))
                if discount <0:
                    print("Giảm giá phải lớn hơn hoặc bằng 0")
                    continue
                else:
                    break
            except ValueError:
                print("Vui lòng nhập số!")
        new_product=Product(product_id,name,price,quantity,discount,)
        self.products.append(new_product)
        print("Thêm sản phẩm thành công!")

    def show_all(self):
        if not self.products:
            print("Danh sách sản phẩm rỗng")
        data=[]
        for product in self.products:
            data.append([
                product.id,
                product.name,
                product.price,
                product.quantity,
                product.discount,
                product.total_revenue,
                product.revenue_type
                ])
            
        print(tabulate(data,headers=("Mã",
    "Tên sản phẩm",
    "Giá",
    "Số lượng",
    "Giảm giá",
    "Tổng doanh thu",
    "Phân loại doanh thu"),tablefmt="github"))

    def update_product(self):
        while True:
            product_id=input("Nhập mã sản phẩm cần cập nhật").strip().upper()
            is_found=False
            if not product_id:
                print("Mã sản phẩm không đc rỗng")
                continue
            for product in self.products:
                if product.id == product_id:
                    while True:
                        try:
                            new_price = int(input("Nhập giá sản phẩm mới: "))
                            if new_price < 0:
                                print("Giá phải >= 0")
                                continue
                            product.price = new_price
                            break
                        except ValueError:
                            print("Vui lòng nhập số!")
                    while True:
                        try:
                            new_quantity = int(input("Nhập số lượng đã bán mới: "))
                            if new_quantity < 0 or new_quantity>10000:
                                print("Số lượng đã bán phải là số nguyên từ 0 đến 10,000")
                                continue
                            product.quantity = new_quantity
                            break
                        except ValueError:
                            print("Vui lòng nhập số!")
                    while True:
                        try:
                            new_discount = int(input("Nhập giảm giá mới: "))
                            if new_discount < 0 :
                                print("giảm giá phải >= 0 ")
                                continue
                            product.discount = new_discount
                            break
                        except ValueError:
                            print("Vui lòng nhập số!")
                    product.calculate_revenue()
                    product.classify_revenue()
                    print("Cập nhật sản phẩm thành công!")
                    is_found=True
                    break 
            if not is_found :
                print("Không tìm thấy mã sản phẩm")
                break
            else:
                break
    def delete_product(self):
        while True:
            product_id=input("Nhập mã sản phẩm cần xóa").strip().upper()
            is_found=False
            if not product_id:
                print("Mã sản phẩm không đc rỗng")
                continue
            for product in self.products:
                if product.id == product_id:
                    self.products.remove(product)
                    print(f"Đã xóa sản phẩm {product}")
                    is_found=True
                    break
            
            if not is_found :
                print("Không tìm thấy mã sản phẩm")
                break

    def search_product(self):
        while True:
            product_id=input("Nhập mã sản phẩm cần xóa").strip().upper()
            is_found=False
            if not product_id:
                print("Mã sản phẩm không đc rỗng")
                continue
            product_show=[]
            for product in self.products:
                if product.id == product_id:
                    product_show.append([
                        product.id,
                        product.name,
                        product.price,
                        product.quantity,
                        product.discount,
                        product.total_revenue,
                        product.revenue_type
                    ])
                    is_found=True
                    break

            if is_found:
                print(tabulate(product_show,headers=["Mã",
    "Tên sản phẩm",
    "Giá",
    "Số lượng",
    "Giảm giá",
    "Tổng doanh thu",
    "Phân loại doanh thu"],tablefmt="github"))
                break
            else:
                print("Không tìm thấy sản phẩm")
                break


    def statistics(self):
        dict={
            "Thấp ":0,
            "Trung bình":0,
            "Khá":0,
            "Cao":0,
        }
        for product in self.products:
            if product.total_revenue < 5000000:
                dict[product.revenue_type]+=1
            elif product.total_revenue > 5000000 and product.total_revenue < 20000000:
                dict[product.revenue_type]+=1
            elif product.total_revenue > 20000000 and product.total_revenue < 50000000:
                dict[product.revenue_type]+=1
            else:
                dict[product.revenue_type]+=1
        
            
            

        print(f'{"Phân loại doanh thu":<20}|{"Số lượng sản phẩm":<20}')
        for  revenue_type, count in dict.items():
            print(f"{revenue_type:<20} {count:<20}")




def main():
    manager=ProductManager()
    while True:
        
        try:
            choice=int(input("""
================ MENU ================
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật sản phẩm
4. Xóa sản phẩm
5. Tìm kiếm sản phẩm
6. Thống kê doanh thu
7. Thoát
=====================================
Nhập lựa chọn của bạn:
                            
"""))

            match choice:
                case 1:
                    manager.show_all()
                case 2:
                    manager.add_product()
                case 3:
                    manager.update_product()
                case 4:
                    manager.delete_product()
                case 5:
                    manager.search_product()
                case 6:
                    manager.statistics()
                case 7:
                    print("Thoát chương trình")
                    break
               



        except ValueError:
            print("Vui lòng nhập số !")

if __name__=="__main__":
    main()