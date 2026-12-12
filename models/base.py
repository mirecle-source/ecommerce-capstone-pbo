
from abc import ABC, abstractmethod


class PaymentGateway(ABC):
    """Abstract class untuk sistem pembayaran."""

    @abstractmethod
    def process_payment(self, amount: float) -> bool:
        """Memproses pembayaran dan mengembalikan status berhasil/gagal."""
        pass


class CreditCardPayment(PaymentGateway):
    """Implementasi pembayaran menggunakan kartu kredit."""

    def process_payment(self, amount: float) -> bool:
        if amount <= 0:
            return False

        print(f"Pembayaran kartu kredit sebesar Rp{amount:,.2f} berhasil.")
        return True


class EWalletPayment(PaymentGateway):
    """Implementasi pembayaran menggunakan e-wallet."""

    def process_payment(self, amount: float) -> bool:
        if amount <= 0:
            return False

        print(f"Pembayaran e-wallet sebesar Rp{amount:,.2f} berhasil.")
        return True
