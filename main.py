"""Application entry point."""

from models.domain import Product, Customer, Order
from models.services import OrderService
from exceptions.custom_exceptions import (
    InsufficientStockError,
    InvalidOrderError,
    PaymentFailedError,
)
from storage.persistence import DataPersistence

def tampilkan_menu_utama() -> None:
    print("\n" + "=" * 45)
    print("  E-COMMERCE INVENTORY & ORDER SYSTEM")
    print("=" * 45)
    print("1. Kelola Produk")
    print("2. Kelola Pelanggan")
    print("3. Buat Pesanan & Pembayaran")
    print("4. Lihat Riwayat Pesanan")
    print("5. Simpan & Keluar")
    print("=" * 45)


def menu_produk(products: list[Product]) -> None:
    while True:
        print("\n--- PENGELOLAAN PRODUK ---")
        print("1. Lihat Daftar Produk & Stok")
        print("2. Tambah Produk Baru")
        print("3. Tambah Produk Diskon")
        print("4. Ubah Harga Produk")
        print("5. Kembali ke Menu Utama")
        pilihan = input("Pilih menu (1-5): ").strip()

        if pilihan == "1":
            if not products:
                print("Belum ada data produk.")
            else:
                for p in products:
                    print(f"[{p.product_id}] {p}")

        elif pilihan == "2":
            try:
                pid = input("ID Produk (misal P004): ").strip()
                if any(p.product_id == pid for p in products):
                    print("Error: ID Produk sudah digunakan.")
                    continue
                nama = input("Nama Produk: ").strip()
                harga = float(input("Harga: "))
                stok = int(input("Stok awal: "))
                produk_baru = Product(pid, nama, harga, stok)
                products.append(produk_baru)
                print(f"Produk '{nama}' berhasil ditambahkan!")
            except (ValueError, TypeError) as e:
                print(f"Input tidak valid: {e}")

        elif pilihan == "3":
            try:
                pid = input("ID Produk (misal P005): ").strip()
                if any(p.product_id == pid for p in products):
                    print("Error: ID Produk sudah digunakan.")
                    continue
                nama = input("Nama Produk: ").strip()
                harga_asli = float(input("Harga Normal: "))
                stok = int(input("Stok awal: "))
                diskon = float(input("Persentase Diskon (0-100): "))
                produk_diskon = Product.create_discounted_product(
                    pid, nama, harga_asli, stok, diskon
                )
                products.append(produk_diskon)
                print(
                    f"Produk diskon '{nama}' berhasil ditambahkan "
                    f"(Harga akhir: Rp{produk_diskon.price:,.2f})!"
                )
            except (ValueError, TypeError) as e:
                print(f"Input tidak valid: {e}")

        elif pilihan == "4":
            pid = input("Masukkan ID Produk yang ingin diubah harganya: ").strip()
            produk = next((p for p in products if p.product_id == pid), None)
            if not produk:
                print("Produk tidak ditemukan.")
                continue
            try:
                harga_baru = float(input(f"Masukkan harga baru untuk {produk.name}: "))
                produk.price = harga_baru
                print("Harga berhasil diperbarui!")
            except ValueError as e:
                print(f"Gagal mengubah harga: {e}")

        elif pilihan == "5":
            break
        else:
            print("Pilihan tidak valid.")



def menu_pelanggan(
    customers: list[Customer],
    orders: list[Order]
) -> None:
    while True:
        print("\n--- PENGELOLAAN PELANGGAN ---")
        print("1. Lihat Daftar Pelanggan")
        print("2. Tambah Pelanggan Baru")
        print("3. Hapus Pelanggan")
        print("4. Kembali ke Menu Utama")

        pilihan = input("Pilih menu (1-4): ").strip()

        if pilihan == "1":
            if not customers:
                print("Belum ada data pelanggan.")
            else:
                for c in customers:
                    print(f"[{c.customer_id}] {c}")

        elif pilihan == "2":
            cid = input("ID Pelanggan (misal C003): ").strip()

            if any(c.customer_id == cid for c in customers):
                print("Error: ID Pelanggan sudah terdaftar.")
                continue

            nama = input("Nama Pelanggan: ").strip()
            email = input("Email Pelanggan: ").strip()

            customers.append(Customer(cid, nama, email))
            print(f"Pelanggan '{nama}' berhasil ditambahkan!")

        elif pilihan == "3":
            if not customers:
                print("Tidak ada pelanggan untuk dihapus.")
                continue

            print("\n--- HAPUS PELANGGAN ---")
            for c in customers:
                print(f"[{c.customer_id}] {c}")

            cid = input("Masukkan ID pelanggan yang ingin dihapus: ").strip()

            pelanggan = next(
                (c for c in customers if c.customer_id == cid),
                None
            )

            if not pelanggan:
                print("Pelanggan tidak ditemukan.")
                continue

            memiliki_pesanan = any(
                o.customer.customer_id == cid for o in orders
            )

            if memiliki_pesanan:
                print(
                    "Pelanggan tidak dapat dihapus karena "
                    "memiliki riwayat pesanan."
                )
                continue

            konfirmasi = input(
                f"Yakin ingin menghapus {pelanggan.name}? (y/n): "
            ).strip().lower()

            if konfirmasi == "y":
                customers.remove(pelanggan)
                print("Pelanggan berhasil dihapus!")
            else:
                print("Penghapusan dibatalkan.")

        elif pilihan == "4":
            break

        else:
            print("Pilihan tidak valid.")




def menu_pesanan(
    products: list[Product],
    customers: list[Customer],
    orders: list[Order]
) -> None:
    print("\n--- PEMBUATAN PESANAN BARU ---")

    if not customers or not products:
        print("Pastikan data pelanggan dan produk tersedia.")
        return

    for c in customers:
        print(f"[{c.customer_id}] {c}")

    cid = input("Masukkan ID Pelanggan: ").strip()
    pelanggan = next(
        (c for c in customers if c.customer_id == cid), None
    )

    if not pelanggan:
        print("Pelanggan tidak ditemukan.")
        return

    items = []

    while True:
        print("\nDaftar Produk Tersedia:")
        for p in products:
            print(f"[{p.product_id}] {p}")

        pid = input(
            "Masukkan ID Produk (atau 'selesai'): "
        ).strip()

        if pid.lower() == "selesai":
            break

        produk = next(
            (p for p in products if p.product_id == pid), None
        )

        if not produk:
            print("Produk tidak ditemukan.")
            continue

        try:
            qty = int(input(f"Jumlah beli ({produk.name}): "))
            items.append((produk, qty))
            print("Produk dimasukkan ke daftar pesanan.")
        except ValueError:
            print("Jumlah harus berupa bilangan bulat.")

    if not items:
        print("Pesanan dibatalkan karena tidak ada barang.")
        return

    service = OrderService()
    order_id = f"ORD-{len(orders) + 1:03d}"

    try:
        pesanan = service.create_order(
            order_id, pelanggan, items
        )

        print("\n--- RINGKASAN PESANAN ---")
        print(f"ID Pesanan : {pesanan.order_id}")
        print(f"Pelanggan  : {pesanan.customer.name}")
        print(f"Subtotal   : Rp{pesanan.subtotal:,.2f}")
        print(f"Pajak      : Rp{pesanan.tax:,.2f}")
        print(f"Total Bayar: Rp{pesanan.total:,.2f}")

        print("\nPilih Metode Pembayaran:")
        print("1. Kartu Kredit")
        print("2. E-Wallet")

        metode = input("Pilihan (1/2): ").strip()

        # Simpan pesanan agar transaksi gagal juga tercatat.
        orders.append(pesanan)

        service.process_order_checkout(pesanan, metode)

    except (InsufficientStockError, InvalidOrderError,
            PaymentFailedError, ValueError) as e:
        print(f"Transaksi tidak dapat diselesaikan: {e}")



def main() -> None:
    storage = DataPersistence("data/app_data.json")
    products, customers, orders = storage.load_data()
    print(
        f"Data berhasil dimuat ({len(products)} produk, "
        f"{len(customers)} pelanggan, {len(orders)} pesanan)."
    )

    while True:
        tampilkan_menu_utama()
        pilihan = input("Pilih menu (1-5): ").strip()

        if pilihan == "1":
            menu_produk(products)
        elif pilihan == "2":
            menu_pelanggan(customers, orders)
        elif pilihan == "3":
            menu_pesanan(products, customers, orders)
        elif pilihan == "4":
            print("\n--- RIWAYAT PESANAN ---")
            if not orders:
                print("Belum ada riwayat pesanan.")
            else:
                for o in orders:
                    print(o)
        elif pilihan == "5":
            storage.save_data(products, customers, orders)
            print("Semua perubahan telah disimpan ke data/app_data.json. Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid, silakan masukkan angka 1-5.")


if __name__ == "__main__":
    main()
