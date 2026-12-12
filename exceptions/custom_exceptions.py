class EcommerceError(Exception):
    """Kelas dasar untuk seluruh custom exception pada sistem e-commerce."""


class InsufficientStockError(EcommerceError):
    """Dipicu ketika stok produk tidak mencukupi jumlah pesanan."""


class PaymentFailedError(EcommerceError):
    """Dipicu ketika metode pembayaran tidak valid atau transaksi gagal."""


class InvalidOrderError(EcommerceError):
    """Dipicu ketika data pesanan atau kuantitas item tidak valid."""