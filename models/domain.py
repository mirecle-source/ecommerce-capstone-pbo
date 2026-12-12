
from datetime import datetime


class Product:
    """Merepresentasikan produk dalam sistem e-commerce."""

    TAX_RATE = 0.11

    def __init__(self, product_id: str, name: str, price: float, stock: int):
        self.product_id = product_id
        self.name = name
        self.__price = 0.0
        self.__stock = 0

        self.price = price
        self.stock = stock

    # Getter dan setter untuk harga
    @property
    def price(self) -> float:
        return self.__price

    @price.setter
    def price(self, value: float):
        if value < 0:
            raise ValueError("Harga tidak boleh negatif.")
        self.__price = value

    # Getter dan setter untuk stok
    @property
    def stock(self) -> int:
        return self.__stock

    @stock.setter
    def stock(self, value: int):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("Stok harus berupa bilangan bulat.")
        if value < 0:
            raise ValueError("Stok tidak boleh negatif.")
        self.__stock = value

    @classmethod
    def create_discounted_product(
        cls,
        product_id: str,
        name: str,
        price: float,
        stock: int,
        discount_percent: float
    ):
        if not 0 <= discount_percent <= 100:
            raise ValueError("Diskon harus antara 0 sampai 100 persen.")

        discounted_price = price * (1 - discount_percent / 100)

        return cls(product_id, name, discounted_price, stock)

    @staticmethod
    def calculate_tax(amount: float) -> float:
        if amount < 0:
            raise ValueError("Jumlah tidak boleh negatif.")
        return amount * Product.TAX_RATE

    def reduce_stock(self, quantity: int):
        if quantity <= 0:
            raise ValueError("Jumlah pembelian harus lebih dari nol.")
        if quantity > self.__stock:
            raise ValueError("Stok produk tidak mencukupi.")

        self.__stock -= quantity

    def __str__(self):
        return (
            f"{self.name} | Harga: Rp{self.price:,.2f} "
            f"| Stok: {self.stock}"
        )


class Customer:
    """Merepresentasikan pelanggan."""

    def __init__(self, customer_id: str, name: str, email: str):
        self.customer_id = customer_id
        self.name = name
        self.email = email

    def __str__(self):
        return f"{self.name} ({self.email})"


class OrderItem:
    """Merepresentasikan satu jenis produk dalam pesanan."""

    def __init__(self, product: Product, quantity: int):
        if quantity <= 0:
            raise ValueError("Jumlah produk harus lebih dari nol.")

        self.product = product
        self.quantity = quantity
        self.unit_price = product.price

    @property
    def subtotal(self) -> float:
        return self.unit_price * self.quantity


class Order:
    """Merepresentasikan pesanan pelanggan."""

    def __init__(self, order_id: str, customer: Customer):
        self.order_id = order_id
        self.customer = customer
        self.created_at = datetime.now()
        self.status = "Pending"
        self.items = []

    def add_item(self, product: Product, quantity: int):
        if quantity > product.stock:
            raise ValueError("Stok produk tidak mencukupi.")

        # Order membuat dan mengelola OrderItem sendiri.
        item = OrderItem(product, quantity)
        self.items.append(item)

    @property
    def subtotal(self) -> float:
        return sum(item.subtotal for item in self.items)

    @property
    def tax(self) -> float:
        return Product.calculate_tax(self.subtotal)

    @property
    def total(self) -> float:
        return self.subtotal + self.tax

    def update_status(self, new_status: str):
        self.status = new_status

    def __str__(self):
        return (
            f"Order {self.order_id} | Pelanggan: {self.customer.name} "
            f"| Total: Rp{self.total:,.2f} | Status: {self.status}"
        )
