from exceptions.custom_exceptions import (
    InsufficientStockError,
    InvalidOrderError,
    PaymentFailedError,
)
from models.base import CreditCardPayment, EWalletPayment, PaymentGateway
from models.domain import Customer, Order, Product


class OrderService:
    """Mengatur alur pembuatan pesanan, validasi stok, pembayaran, dan pembaruan status."""

    def select_payment_gateway(self, method: str) -> PaymentGateway:
        """Memilih instance gateway pembayaran berdasarkan input pengguna."""
        if not isinstance(method, str):
            raise PaymentFailedError(f"Metode pembayaran '{method}' tidak valid.")

        normalized = method.strip().lower()
        if normalized in {"1", "kartu kredit", "credit card", "credit_card", "cc"}:
            return CreditCardPayment()
        if normalized in {"2", "e-wallet", "ewallet", "e_wallet"}:
            return EWalletPayment()
        raise PaymentFailedError(f"Metode pembayaran '{method}' tidak valid.")

    def create_order(
        self,
        order_id: str,
        customer: Customer,
        items: list[tuple[Product, int]],
    ) -> Order:
        """Membuat objek Order baru dan menambahkan item dengan validasi awal."""
        if not items:
            raise InvalidOrderError("Pesanan harus memiliki minimal satu produk.")

        order = Order(order_id=order_id, customer=customer)
        requested_quantities: dict[int, int] = {}

        for product, quantity in items:
            if not isinstance(product, Product):
                raise InvalidOrderError("Item produk tidak valid.")
            if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
                raise InvalidOrderError(
                    f"Jumlah pembelian untuk '{product.name}' harus berupa bilangan bulat > 0."
                )

            product_key = id(product)
            total_requested = requested_quantities.get(product_key, 0) + quantity
            if total_requested > product.stock:
                raise InsufficientStockError(
                    f"Stok '{product.name}' tersisa {product.stock}, "
                    f"tidak cukup untuk total pesanan {total_requested} unit."
                )

            requested_quantities[product_key] = total_requested
            order.add_item(product, quantity)

        return order

    def process_order_checkout(
        self,
        order: Order,
        payment_method: str | PaymentGateway,
    ) -> bool:
        """Memvalidasi stok, memproses pembayaran, serta memperbarui stok dan status pesanan."""
        if not order.items:
            raise InvalidOrderError("Tidak dapat memproses pesanan kosong.")
        if order.status == "Paid":
            raise InvalidOrderError(
                f"Pesanan {order.order_id} sudah lunas dan tidak dapat diproses ulang."
            )

        is_success = False

        try:
            required_stock: dict[int, tuple[Product, int]] = {}
            for item in order.items:
                product_key = id(item.product)
                _, current_qty = required_stock.get(product_key, (item.product, 0))
                required_stock[product_key] = (item.product, current_qty + item.quantity)

            for product, total_qty in required_stock.values():
                if total_qty > product.stock:
                    raise InsufficientStockError(
                        f"Stok '{product.name}' tersisa {product.stock}, "
                        f"tidak mencukupi untuk total {total_qty} unit saat proses pembayaran."
                    )

            gateway = (
                payment_method
                if isinstance(payment_method, PaymentGateway)
                else self.select_payment_gateway(payment_method)
            )

            payment_ok = gateway.process_payment(order.total)
            if not payment_ok:
                raise PaymentFailedError(
                    f"Pembayaran untuk pesanan {order.order_id} "
                    f"sebesar Rp{order.total:,.2f} gagal diproses."
                )

        except (InsufficientStockError, PaymentFailedError, InvalidOrderError) as exc:
            order.update_status("Failed")
            print(f"[ERROR] Transaksi {order.order_id} gagal: {exc}")
            raise

        else:
            for item in order.items:
                item.product.reduce_stock(item.quantity)
            order.update_status("Paid")
            is_success = True
            print(
                f"[BERHASIL] Pesanan {order.order_id} lunas "
                f"(Subtotal: Rp{order.subtotal:,.2f}, Pajak: Rp{order.tax:,.2f}, "
                f"Total: Rp{order.total:,.2f}). Stok telah diperbarui."
            )

        finally:
            print(
                f"[INFO] Proses selesai untuk pesanan {order.order_id} | "
                f"Status saat ini: {order.status}"
            )

        return is_success