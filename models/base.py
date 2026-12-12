from abc import ABC, abstractmethod


class PaymentGateway(ABC):
    """Abstract class untuk sistem pembayaran."""

    def __init__(self, gateway_name: str):
        super().__init__()
        self.gateway_name = gateway_name

    @abstractmethod
    def process_payment(self, amount: float) -> bool:
        """Memproses pembayaran dan mengembalikan status berhasil/gagal."""
        pass


class CreditCardPayment(PaymentGateway):
    """Implementasi pembayaran menggunakan kartu kredit."""

    def __init__(self):
        super().__init__("Kartu Kredit")

    def process_payment(self, amount: float) -> bool:
        if amount <= 0:
            return False

        print(
            f"Pembayaran {self.gateway_name} "
            f"sebesar Rp{amount:,.2f} berhasil."
        )
        return True


class EWalletPayment(PaymentGateway):
    """Implementasi pembayaran menggunakan e-wallet."""

    def __init__(self):
        super().__init__("E-Wallet")

    def process_payment(self, amount: float) -> bool:
        if amount <= 0:
            return False

        print(
            f"Pembayaran {self.gateway_name} "
            f"sebesar Rp{amount:,.2f} berhasil."
        )
        return True
