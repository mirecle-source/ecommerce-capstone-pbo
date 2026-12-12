import json
from datetime import datetime
from pathlib import Path
from models.domain import Product, Customer, Order, OrderItem


class DataPersistence:
    """Mengelola pembacaan dan penyimpanan data aplikasi ke berkas JSON."""

    def __init__(self, filepath: str = "data/app_data.json"):
        self.filepath = Path(filepath)

    def save_data(
        self,
        products: list[Product],
        customers: list[Customer],
        orders: list[Order]
    ) -> None:
        """Menyimpan daftar objek domain ke dalam berkas JSON."""
        self.filepath.parent.mkdir(parents=True, exist_ok=True)

        data = {
            "products": [
                {
                    "product_id": p.product_id,
                    "name": p.name,
                    "price": p.price,
                    "stock": p.stock,
                }
                for p in products
            ],
            "customers": [
                {
                    "customer_id": c.customer_id,
                    "name": c.name,
                    "email": c.email,
                }
                for c in customers
            ],
            "orders": [
                {
                    "order_id": o.order_id,
                    "customer_id": o.customer.customer_id,
                    "created_at": o.created_at.isoformat(),
                    "status": o.status,
                    "items": [
                        {
                            "product_id": item.product.product_id,
                            "quantity": item.quantity,
                            "unit_price": item.unit_price,
                        }
                        for item in o.items
                    ],
                }
                for o in orders
            ],
        }

        with self.filepath.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load_data(self) -> tuple[list[Product], list[Customer], list[Order]]:
        """Membaca berkas JSON dan merekonstruksi kembali menjadi objek Python."""
        if not self.filepath.exists():
            self.save_data([], [], [])
            return [], [], []

        with self.filepath.open("r", encoding="utf-8") as file:
            raw_data = json.load(file)

        # 1. Rekonstruksi objek Product
        products: list[Product] = []
        product_map: dict[str, Product] = {}
        for p_data in raw_data.get("products", []):
            prod = Product(
                product_id=p_data["product_id"],
                name=p_data["name"],
                price=float(p_data["price"]),
                stock=int(p_data["stock"]),
            )
            products.append(prod)
            product_map[prod.product_id] = prod

        # 2. Rekonstruksi objek Customer
        customers: list[Customer] = []
        customer_map: dict[str, Customer] = {}
        for c_data in raw_data.get("customers", []):
            cust = Customer(
                customer_id=c_data["customer_id"],
                name=c_data["name"],
                email=c_data["email"],
            )
            customers.append(cust)
            customer_map[cust.customer_id] = cust

        # 3. Rekonstruksi objek Order beserta OrderItem di dalamnya
        orders: list[Order] = []
        for o_data in raw_data.get("orders", []):
            customer = customer_map.get(o_data["customer_id"])
            if not customer:
                continue

            order = Order(order_id=o_data["order_id"], customer=customer)
            order.created_at = datetime.fromisoformat(o_data["created_at"])
            order.status = o_data["status"]

            for item_data in o_data.get("items", []):
                product = product_map.get(item_data["product_id"])
                if product:
                    item = OrderItem(product=product, quantity=int(item_data["quantity"]))
                    item.unit_price = float(item_data["unit_price"])
                    order.items.append(item)

            orders.append(order)

        return products, customers, orders