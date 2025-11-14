from abc import ABC, abstractmethod  # Impor ABC dan abstractmethod untuk membuat kelas abstrak

class LibraryItem(ABC):  # Definisi kelas abstrak dasar untuk item perpustakaan
    """
    Kelas abstrak dasar untuk semua item perpustakaan.
    Mengenkapsulasi atribut umum seperti item_id dan title.
    """
    def __init__(self, item_id, title):  # Konstruktor untuk LibraryItem
        self.__item_id = item_id  # Atribut privat untuk ID item
        self._title = title       # Atribut terproteksi untuk judul

    @property  # Dekorator property untuk item_id
    def item_id(self):  # Getter untuk item_id
        """Property untuk mengakses ID item."""
        return self.__item_id  # Kembalikan item_id privat

    @property  # Dekorator property untuk title
    def title(self):  # Getter untuk title
        """Property untuk mengakses judul."""
        return self._title  # Kembalikan title terproteksi

    @abstractmethod  # Dekorator untuk method abstrak
    def display_info(self):  # Method abstrak yang akan diimplementasikan oleh subclass
        """Method abstrak untuk menampilkan informasi item."""
        pass  # Placeholder untuk method abstrak

class Book(LibraryItem):  # Definisi subclass Book yang mewarisi dari LibraryItem
    """
    Subclass untuk item Buku, mewarisi dari LibraryItem.
    Menambahkan atribut author dan mengimplementasikan display_info.
    """
    def __init__(self, item_id, title, author):  # Konstruktor untuk Book
        super().__init__(item_id, title)  # Panggil konstruktor parent
        self._author = author  # Atribut terproteksi untuk penulis

    @property  # Dekorator property untuk author
    def author(self):  # Getter untuk author
        """Property untuk mengakses penulis."""
        return self._author  # Kembalikan author terproteksi

    def display_info(self):  # Implementasi method abstrak untuk Book
        """Menampilkan informasi buku."""
        return f"ID Buku: {self.item_id}, Judul: {self.title}, Penulis: {self.author}"  # Format info buku

class Magazine(LibraryItem):  # Definisi subclass Magazine yang mewarisi dari LibraryItem
    """
    Subclass untuk item Majalah, mewarisi dari LibraryItem.
    Menambahkan atribut issue_number dan mengimplementasikan display_info.
    """
    def __init__(self, item_id, title, issue_number):  # Konstruktor untuk Magazine
        super().__init__(item_id, title)  # Panggil konstruktor parent
        self._issue_number = issue_number  # Atribut terproteksi untuk nomor edisi

    @property  # Dekorator property untuk issue_number
    def issue_number(self):  # Getter untuk issue_number
        """Property untuk mengakses nomor edisi."""
        return self._issue_number  # Kembalikan issue_number terproteksi

    def display_info(self):  # Implementasi method abstrak untuk Magazine
        """Menampilkan informasi majalah."""
        return f"ID Majalah: {self.item_id}, Judul: {self.title}, Edisi: {self.issue_number}"  # Format info majalah

class Library:  # Definisi kelas Library untuk mengelola koleksi
    """
    Kelas untuk mengelola koleksi perpustakaan.
    Menyediakan method untuk menambah, menampilkan, dan mencari item.
    """
    def __init__(self):  # Konstruktor untuk Library
        self._items = []  # List terproteksi untuk menyimpan item

    def add_item(self, item):  # Method untuk menambah item ke koleksi
        """Menambahkan item ke koleksi perpustakaan."""
        self._items.append(item)  # Tambahkan item ke list

    def display_items(self):  # Method untuk menampilkan semua item
        """Menampilkan semua item di perpustakaan."""
        if not self._items:  # Periksa apakah list kosong
            print("Tidak ada item di perpustakaan.")  # Cetak pesan jika kosong
        else:  # Jika tidak kosong
            for item in self._items:  # Loop melalui item
                print(item.display_info())  # Cetak info setiap item

    def search_item(self, query):  # Method untuk mencari item
        """Mencari item berdasarkan judul atau ID."""
        results = [item for item in self._items if query.lower() in item.title.lower() or query == str(item.item_id)]  # List comprehension untuk pencarian
        return results  # Kembalikan list item yang cocok

def main():  # Fungsi utama untuk eksekusi program
    """
    Fungsi utama untuk menjalankan sistem manajemen perpustakaan.
    Menyediakan menu untuk interaksi pengguna.
    """
    library = Library()  # Buat instance Library
    while True:  # Loop tak terbatas untuk menu
        print("\nSistem Manajemen Perpustakaan")  # Cetak header menu
        print("1. Tambah Buku")  # Opsi 1
        print("2. Tambah Majalah")  # Opsi 2
        print("3. Tampilkan Semua Item")  # Opsi 3
        print("4. Cari Item")  # Opsi 4
        print("5. Keluar")  # Opsi 5
        choice = input("Pilih opsi: ")  # Dapatkan pilihan pengguna

        if choice == '1':  # Jika pilih tambah buku
            try:  # Blok try untuk validasi input
                item_id = int(input("Masukkan ID Buku: "))  # Dapatkan ID buku
                title = input("Masukkan Judul Buku: ")  # Dapatkan judul buku
                author = input("Masukkan Penulis: ")  # Dapatkan penulis buku
                book = Book(item_id, title, author)  # Buat instance Book
                library.add_item(book)  # Tambah buku ke perpustakaan
                print("Buku berhasil ditambahkan.")  # Pesan sukses
            except ValueError:  # Tangkap ID tidak valid
                print("ID tidak valid. Masukkan angka.")  # Pesan error

        elif choice == '2':  # Jika pilih tambah majalah
            try:  # Blok try untuk validasi input
                item_id = int(input("Masukkan ID Majalah: "))  # Dapatkan ID majalah
                title = input("Masukkan Judul Majalah: ")  # Dapatkan judul majalah
                issue_number = input("Masukkan Nomor Edisi: ")  # Dapatkan nomor edisi
                magazine = Magazine(item_id, title, issue_number)  # Buat instance Magazine
                library.add_item(magazine)  # Tambah majalah ke perpustakaan
                print("Majalah berhasil ditambahkan.")  # Pesan sukses
            except ValueError:  # Tangkap ID tidak valid
                print("ID tidak valid. Masukkan angka.")  # Pesan error

        elif choice == '3':  # Jika pilih tampilkan item
            library.display_items()  # Panggil method tampilkan

        elif choice == '4':  # Jika pilih cari
            query = input("Masukkan judul atau ID untuk dicari: ")  # Dapatkan query pencarian
            results = library.search_item(query)  # Cari item
            if results:  # Jika hasil ditemukan
                for item in results:  # Loop melalui hasil
                    print(item.display_info())  # Cetak setiap hasil
            else:  # Jika tidak ada hasil
                print("Tidak ada item ditemukan.")  # Pesan tidak ada hasil

        elif choice == '5':  # Jika pilih keluar
            print("Keluar...")  # Pesan keluar
            break  # Hentikan loop

        else:  # Pilihan tidak valid
            print("Pilihan tidak valid. Coba lagi.")  # Pesan error

if __name__ == "__main__":  # Periksa apakah script dijalankan langsung
    main()  # Panggil fungsi main