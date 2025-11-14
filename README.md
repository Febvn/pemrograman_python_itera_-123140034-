# Sistem Manajemen Perpustakaan Sederhana

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![OOP](https://img.shields.io/badge/OOP-Concepts-green.svg)
![Graphviz](https://img.shields.io/badge/Graphviz-Diagrams-orange.svg)

## Daftar Isi
- [Deskripsi](#deskripsi)
- [Dependencies](#dependencies)
- [Fitur Utama](#fitur-utama)
- [Konsep OOP yang Diterapkan](#konsep-oop-yang-diterapkan)
- [Struktur Class](#struktur-class)
- [Cara Menjalankan](#cara-menjalankan)
- [Contoh Penggunaan](#contoh-penggunaan)
- [Dokumentasi Gambar](#dokumentasi-gambar)
- [Dokumentasi Kode](#dokumentasi-kode)

## Deskripsi
Sistem manajemen perpustakaan sederhana yang dibuat menggunakan konsep Object-Oriented Programming (OOP) di Python. Program ini mengimplementasikan konsep class, inheritance, encapsulation, dan polymorphism untuk mengelola koleksi item perpustakaan seperti buku dan majalah.

## Dependencies
- **Python**: 3.8 atau versi lebih baru
- **graphviz** (untuk generate diagram): `pip install graphviz`
- **Graphviz executables** (untuk Windows): `winget install Graphviz.Graphviz`

## Fitur Utama
- Menambahkan buku atau majalah ke perpustakaan
- Menampilkan semua item yang tersedia
- Mencari item berdasarkan judul atau ID
- Menu interaktif untuk navigasi

## Konsep OOP yang Diterapkan
- **Abstract Class**: `LibraryItem` sebagai base class abstrak
- **Inheritance**: `Book` dan `Magazine` mewarisi dari `LibraryItem`
- **Encapsulation**: Penggunaan private (`__item_id`) dan protected (`_title`, `_author`, dll.) attributes
- **Polymorphism**: Method `display_info()` diimplementasikan berbeda di setiap subclass
- **Property Decorator**: Digunakan untuk mengakses attributes seperti `item_id`, `title`, `author`, `issue_number`

## Struktur Class
```
LibraryItem (Abstract)
├── __item_id (private)
├── _title (protected)
├── item_id (property)
├── title (property)
└── display_info() (abstract)

Book (inherits LibraryItem)
├── _author (protected)
├── author (property)
└── display_info() (overridden)

Magazine (inherits LibraryItem)
├── _issue_number (protected)
├── issue_number (property)
└── display_info() (overridden)

Library
├── _items (protected list)
├── add_item()
├── display_items()
└── search_item()
```

## Cara Menjalankan

### Menjalankan Sistem Perpustakaan
1. Pastikan Python dan dependencies terinstall
2. Jalankan perintah: `python library_system.py`
3. Ikuti menu interaktif untuk menambah, menampilkan, atau mencari item

### Generate Diagram Class
1. Pastikan Graphviz library dan executables terinstall
2. Jalankan perintah: `python generate_diagram.py`
3. File `class_diagram.png` akan dibuat otomatis

## Contoh Penggunaan
- Pilih opsi 1 untuk menambah buku (masukkan ID, judul, penulis)
- Pilih opsi 2 untuk menambah majalah (masukkan ID, judul, nomor edisi)
- Pilih opsi 3 untuk melihat semua item
- Pilih opsi 4 untuk mencari berdasarkan judul atau ID
- Pilih opsi 5 untuk keluar

## Dokumentasi Gambar

### Diagram Class
![Diagram Class](class_diagram.png)
*Diagram yang menunjukkan struktur hierarki class dalam sistem perpustakaan, termasuk LibraryItem sebagai base class abstrak, Book dan Magazine sebagai subclass, serta Library sebagai container untuk mengelola item-item perpustakaan.*

### Output Program
![Output 1](hasil.png)
*Contoh output pertama menunjukkan hasil menjalankan program, termasuk menu interaktif dan tampilan item yang ditambahkan.*

![Output 2](hasil2.png)
*Contoh output kedua menunjukkan hasil pencarian atau tampilan detail item dalam perpustakaan.*

## Dokumentasi Kode
Kode telah didokumentasikan dengan komentar di setiap class dan method penting untuk menjelaskan fungsinya.