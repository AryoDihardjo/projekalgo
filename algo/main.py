from database import init_database, get_db_connection
from admin import crud_customers, set_price, view_reports, change_password, change_username
from operator_module import input_transaction, search_farmers, view_transaction_history
from utils import clear_screen, print_header

def login():
    """User login function"""
    print_header("LOGIN SISTEM PENGGILINGAN PADI")
    username = input("Username: ").strip()
    password = input("Password: ").strip()
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT * FROM users 
        WHERE username = ? AND password = ?
    ''', (username, password))
    user = cursor.fetchone()
    conn.close()
    
    if user:
        return {
            'username': user['username'],
            'role': user['role']
        }
    else:
        print("\nUsername atau password salah!")
        return None

def admin_menu(username: str):
    """Admin menu"""
    while True:
        clear_screen()
        print_header("MENU ADMIN")
        print(f"Selamat datang, {username}!")
        print()
        print("1. Manajemen Data Pelanggan (Petani)")
        print("2. Atur Harga Jasa per kg")
        print("3. Lihat Laporan Penggilingan")
        print("4. Ubah Password")
        print("5. Ubah Username")
        print("0. Logout")
        
        choice = input("\nPilih menu: ")
        
        if choice == "1":
            crud_customers()
        elif choice == "2":
            set_price()
        elif choice == "3":
            view_reports()
        elif choice == "4":
            change_password(username)
        elif choice == "5":
            new_username = change_username(username)
            if new_username:
                # Logout after username change
                print("\nAnda akan logout untuk login ulang dengan username baru.")
                input("Tekan Enter untuk melanjutkan...")
                break
        elif choice == "0":
            break
        else:
            print("Pilihan tidak valid!")
            input("Tekan Enter untuk melanjutkan...")

def operator_menu(username: str):
    """Operator menu"""
    while True:
        clear_screen()
        print_header("MENU OPERATOR")
        print(f"Selamat datang, {username}!")
        print()
        print("1. Input Transaksi Penggilingan")
        print("2. Cari Petani")
        print("3. Lihat Riwayat Transaksi")
        print("4. Ubah Password")
        print("5. Ubah Username")
        print("0. Logout")
        
        choice = input("\nPilih menu: ")
        
        if choice == "1":
            input_transaction(username)
        elif choice == "2":
            search_farmers()
        elif choice == "3":
            view_transaction_history()
        elif choice == "4":
            change_password(username)
        elif choice == "5":
            new_username = change_username(username)
            if new_username:
                # Logout after username change
                print("\nAnda akan logout untuk login ulang dengan username baru.")
                input("Tekan Enter untuk melanjutkan...")
                break
        elif choice == "0":
            break
        else:
            print("Pilihan tidak valid!")
            input("Tekan Enter untuk melanjutkan...")

def main():
    """Main application function"""
    # Initialize database
    init_database()
    
    while True:
        clear_screen()
        print_header("SISTEM TRANSAKSI PENGGILINGAN PADI")
        print("Selamat datang di Sistem Transaksi Penggilingan Padi")
        print()
        print("1. Login")
        print("0. Keluar")
        
        choice = input("\nPilih menu: ")
        
        if choice == "1":
            user = login()
            if user:
                if user['role'] == 'admin':
                    admin_menu(user['username'])
                elif user['role'] == 'operator':
                    operator_menu(user['username'])
        elif choice == "0":
            print("\nTerima kasih! Sampai jumpa.")
            break
        else:
            print("Pilihan tidak valid!")
            input("Tekan Enter untuk melanjutkan...")

if __name__ == "__main__":
    main()

