import os

# Dictionary untuk menyimpan data produk (Database sementara)
# Format: { 'barcode': {'nama': 'Nama Produk', 'harga': 10000} }
inventory = {}

def bersihkan_layar():
    """Membersihkan layar terminal agar rapi"""
    os.system('cls' if os.name == 'nt' else 'clear')

def format_rupiah(angka):
    """Mengubah angka menjadi format mata uang Rupiah"""
    return f"Rp {angka:,}".replace(",", ".")

def input_data_produk():
    """Fungsi untuk memasukkan data produk baru"""
    bersihkan_layar()
    print("--- MENU TAMBAH PRODUK ---")
    print("Ketik 'selesai' pada barcode untuk kembali ke menu utama.\n")
    
    while True:
        barcode = input("Masukkan Kode Barcode: ")
        
        if barcode.lower() == 'selesai':
            break
            
        if barcode in inventory:
            print(f"(!) Barcode {barcode} sudah ada: {inventory[barcode]['nama']}")
            update = input("Update harga? (y/n): ")
            if update.lower() != 'y':
                continue

        nama = input("Masukkan Nama Produk : ")
        try:
            harga = int(input("Masukkan Harga Produk: "))
            # Simpan ke dictionary
            inventory[barcode] = {'nama': nama, 'harga': harga}
            print(f"✓ Berhasil menambahkan: {nama}\n")
        except ValueError:
            print("(!) Harga harus berupa angka!\n")

def jalankan_transaksi():
    """Fungsi utama kasir untuk memproses belanjaan"""
    bersihkan_layar()
    print("--- MENU KASIR / TRANSAKSI ---")
    print("Ketik 'bayar' pada barcode untuk menyelesaikan transaksi.\n")
    
    keranjang = []
    total_tagihan = 0
    
    # Proses Scan Barcode
    while True:
        barcode = input("Scan/Input Barcode: ")
        
        if barcode.lower() == 'bayar':
            if not keranjang:
                print("Keranjang kosong, transaksi dibatalkan.")
                input("\nTekan Enter untuk kembali...")
                return
            break
            
        if barcode in inventory:
            produk = inventory[barcode]
            try:
                qty = int(input(f"  > Masukkan Jumlah {produk['nama']}: "))
            except ValueError:
                qty = 1
                
            subtotal = produk['harga'] * qty
            
            # Masukkan ke list keranjang
            item_belanja = {
                'nama': produk['nama'],
                'harga': produk['harga'],
                'qty': qty,
                'subtotal': subtotal
            }
            keranjang.append(item_belanja)
            total_tagihan += subtotal
            
            print(f"  + Ditambahkan: {produk['nama']} x{qty} = {format_rupiah(subtotal)}")
            print(f"  (Total Sementara: {format_rupiah(total_tagihan)})\n")
        else:
            print("(!) Produk tidak ditemukan/belum terdaftar.\n")

    # Cetak Struk
    bersihkan_layar()
    print("======================================")
    print("           STRUK PEMBELIAN            ")
    print("======================================")
    print(f"{'PRODUK':<20} {'QTY':<5} {'SUBTOTAL':>10}")
    print("-" * 38)
    
    for item in keranjang:
        print(f"{item['nama']:<20} {item['qty']:<5} {format_rupiah(item['subtotal']):>10}")
        
    print("-" * 38)
    print(f"TOTAL TAGIHAN : {format_rupiah(total_tagihan)}")
    print("======================================\n")
    
    # Proses Pembayaran
    while True:
        try:
            bayar = int(input("Uang Tunai: Rp "))
            if bayar >= total_tagihan:
                kembali = bayar - total_tagihan
                print(f"Kembalian : {format_rupiah(kembali)}")
                print("\nTerima kasih telah berbelanja!")
                break
            else:
                print(f"Uang kurang {format_rupiah(total_tagihan - bayar)}")
        except ValueError:
            print("Masukkan nominal angka yang benar.")
            
    input("\nTekan Enter untuk kembali ke menu utama...")

def main_menu():
    """Menu Utama Aplikasi"""
    while True:
        bersihkan_layar()
        print("=== APLIKASI KASIR PYTHON ===")
        print("1. Input Data Produk (Admin)")
        print("2. Mulai Transaksi (Kasir)")
        print("3. Lihat Daftar Produk")
        print("4. Keluar")
        
        pilihan = input("\nPilih menu (1-4): ")
        
        if pilihan == '1':
            input_data_produk()
        elif pilihan == '2':
            if not inventory:
                print("\n(!) Belum ada data produk. Silakan input produk dulu (Menu 1).")
                input("Tekan Enter...")
            else:
                jalankan_transaksi()
        elif pilihan == '3':
            bersihkan_layar()
            print("--- DAFTAR PRODUK ---")
            if not inventory:
                print("Kosong.")
            for kode, data in inventory.items():
                print(f"[{kode}] {data['nama']} - {format_rupiah(data['harga'])}")
            input("\nTekan Enter kembali...")
        elif pilihan == '4':
            print("Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid.")

if __name__ == "__main__":
    main_menu()