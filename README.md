# E-Commerce Inventory & Order Processing System

Proyek Capstone Pemrograman Berorientasi Objek (PBO) menggunakan Python 3.12. Aplikasi ini digunakan untuk mengelola produk, pelanggan, pesanan, pembayaran simulasi, dan penyimpanan data menggunakan JSON.

## 1. Fitur Aplikasi

- Melihat, menambahkan, dan mengubah data produk.
- Membuat produk dengan harga diskon.
- Mengelola data pelanggan.
- Membuat pesanan dan menghitung subtotal, pajak, serta total pembayaran.
- Simulasi pembayaran menggunakan kartu kredit dan e-wallet.
- Validasi stok dan pengurangan stok setelah pembayaran berhasil.
- Melihat riwayat pesanan.
- Menyimpan dan memuat data menggunakan JSON.
- Menghapus pelanggan yang belum memiliki riwayat pesanan.

## 2. Konsep PBO yang Diterapkan

- **Abstraction:** menggunakan `PaymentGateway` sebagai abstract class.
- **Inheritance:** `CreditCardPayment` dan `EWalletPayment` mewarisi `PaymentGateway`.
- **Encapsulation:** atribut harga dan stok pada `Product` dilindungi menggunakan atribut private dan property.
- **Composition:** `Order` mengelola objek `OrderItem`.
- **Aggregation:** `Order` menggunakan objek `Customer` dan `Product` yang dibuat secara terpisah.
- **Class Method:** menggunakan `create_discounted_product()`.
- **Static Method:** menggunakan `calculate_tax()`.
- **Exception Handling:** menggunakan custom exception untuk menangani kesalahan transaksi.

## 3. Struktur Folder

```text
ecommerce-capstone-pbo/
├── models/
│   ├── __init__.py
│   ├── base.py
│   ├── domain.py
│   └── services.py
├── exceptions/
│   ├── __init__.py
│   └── custom_exceptions.py
├── storage/
│   ├── __init__.py
│   └── persistence.py
├── data/
│   └── app_data.json
├── main.py
└── README.md
```

## 4. Persyaratan

- Python 3.12
- Tidak memerlukan library eksternal tambahan.

## 5. Cara Menjalankan

Buka terminal pada folder utama proyek, kemudian jalankan:

```bash
python main.py
```

## 6. Penyimpanan Data

Data produk, pelanggan, dan pesanan disimpan dalam file:

`data/app_data.json`

Data dimuat ketika aplikasi dijalankan dan disimpan kembali ketika pengguna memilih menu **Simpan & Keluar**.

## 7. Catatan

Pembayaran pada aplikasi ini merupakan simulasi untuk keperluan pembelajaran. Aplikasi tidak melakukan transaksi uang sungguhan.
