import sys
import os

def clear():
    # Use 'cls' for Windows (os.name is 'nt') and 'clear' for Linux/macOS
    os.system('cls' if os.name == 'nt' else 'clear')

def move_cursor(x,y):
    # \033[ is the escape initiator; H moves to the absolute position
    sys.stdout.write(f"\033[{y};{x}H")
    sys.stdout.flush()

def load_data():
    barang = {}
    
    with open('data.txt', 'r') as file:
        for baris in file:
            if baris.strip() == '':
                continue
            kode, nama, harga = baris.strip().split(',')
            barang[kode] = (nama, int(harga))
    return barang

def header():
    garis = '==============================================='
    clear()
    move_cursor(0,1)
    print(garis)
    move_cursor(0, 2)
    print('Kode')
    move_cursor(10, 2)
    print('Nama')
    move_cursor(20, 2)
    print('Harga')
    move_cursor(30, 2)
    print('Jumlah')
    move_cursor(40, 2)
    print('Total')
    move_cursor(0, 3)
    print(garis)
    
    
def total_akhir(total_semua,baris):
    # Tampilkan total semua
        move_cursor(0, baris + 1)
        print(f'Total semua: {total_semua}')
        
        # Pembayaran
        move_cursor(0, baris + 4)
        bayar = int(input('Bayar: '))
        
        kembalian = bayar - total_semua
        print(f'Kembalian: {kembalian}')
        
        input('Tekan ENTER untuk Transaksi Baru.....')
    

def inputan(baris, barang):
    total_semua = 0
    
    while True:
        move_cursor(0, baris)
        kode = input()
        
        if kode == '':
            total_akhir(total_semua,baris)
            break
        
        if kode not in barang:
            move_cursor(10, baris)
            print('Kode kamu salah')

            move_cursor(10, baris)
            print(' ' * 20)
            continue
        
        nama, harga = barang[kode]
        
        move_cursor(10, baris)
        print(nama)
        
        move_cursor(20, baris)
        print(harga)
        
        move_cursor(30, baris)
        jumlah = int(input())
        
        total = harga * jumlah
        total_semua += total
        
        move_cursor(40, baris)
        print(total)
        
        baris += 2
        if kode == '':
            break
        
    return total_semua
        
        
while True:
    baris = 4
    header()
    barang = load_data()
    inputan(baris,barang)