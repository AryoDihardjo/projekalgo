from database import get_db_connection
from models import Customer, Price, Transaction
from utils import format_rupiah, print_header, print_separator, input_float, input_int
from datetime import datetime

def crud_customers():
    """CRUD operations for customers"""
    while True:
        print_header("MANAJEMEN DATA PELANGGAN (PETANI)")
        print("1. Tambah Pelanggan")
        print("2. Lihat Semua Pelanggan")
        print("3. Cari Pelanggan")
        print("4. Edit Pelanggan")
        print("5. Hapus Pelanggan")
        print("0. Kembali")
        
        choice = input("\nPilih menu: ")
        
        if choice == "1":
            add_customer()
        elif choice == "2":
            view_all_customers()
        elif choice == "3":
            search_customer()
        elif choice == "4":
            edit_customer()
        elif choice == "5":
            delete_customer()
        elif choice == "0":
            break
        else:
            print("Pilihan tidak valid!")

def add_customer():
    """Add new customer"""
    print_header("TAMBAH PELANGGAN BARU")
    name = input("Nama Petani: ").strip()
    if not name:
        print("Nama tidak boleh kosong!")
        input("Tekan Enter untuk melanjutkan...")
        return
    
    phone = input("No. Telepon (opsional): ").strip()
    address = input("Alamat (opsional): ").strip()
    
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute('''
            INSERT INTO customers (name, phone, address, created_at)
            VALUES (?, ?, ?, ?)
        ''', (name, phone, address, datetime.now().isoformat()))
        conn.commit()
        print(f"\n✓ Pelanggan '{name}' berhasil ditambahkan!")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        conn.close()
    
    input("\nTekan Enter untuk melanjutkan...")

def view_all_customers():
    """View all customers"""
    print_header("DAFTAR SEMUA PELANGGAN")
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM customers ORDER BY name')
    customers = cursor.fetchall()
    conn.close()
    
    if not customers:
        print("Belum ada data pelanggan.")
    else:
        print(f"{'ID':<5} {'Nama':<25} {'Telepon':<15} {'Alamat':<30}")
        print_separator()
        for customer in customers:
            print(f"{customer['id']:<5} {customer['name']:<25} {customer['phone'] or '-':<15} {customer['address'] or '-':<30}")
    
    input("\nTekan Enter untuk melanjutkan...")

def search_customer():
    """Search customer by name or phone"""
    print_header("CARI PELANGGAN")
    keyword = input("Masukkan nama atau nomor telepon: ").strip()
    
    if not keyword:
        print("Keyword tidak boleh kosong!")
        input("Tekan Enter untuk melanjutkan...")
        return
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT * FROM customers 
        WHERE name LIKE ? OR phone LIKE ?
        ORDER BY name
    ''', (f'%{keyword}%', f'%{keyword}%'))
    customers = cursor.fetchall()
    conn.close()
    
    if not customers:
        print("Pelanggan tidak ditemukan.")
    else:
        print(f"\n{'ID':<5} {'Nama':<25} {'Telepon':<15} {'Alamat':<30}")
        print_separator()
        for customer in customers:
            print(f"{customer['id']:<5} {customer['name']:<25} {customer['phone'] or '-':<15} {customer['address'] or '-':<30}")
    
    input("\nTekan Enter untuk melanjutkan...")

def edit_customer():
    """Edit customer information"""
    print_header("EDIT PELANGGAN")
    customer_id = input_int("Masukkan ID Pelanggan: ")
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM customers WHERE id = ?', (customer_id,))
    customer = cursor.fetchone()
    
    if not customer:
        print("Pelanggan tidak ditemukan!")
        conn.close()
        input("Tekan Enter untuk melanjutkan...")
        return
    
    print(f"\nData saat ini:")
    print(f"Nama: {customer['name']}")
    print(f"Telepon: {customer['phone'] or '-'}")
    print(f"Alamat: {customer['address'] or '-'}")
    print()
    
    name = input(f"Nama baru (Enter untuk tidak mengubah): ").strip()
    phone = input(f"Telepon baru (Enter untuk tidak mengubah): ").strip()
    address = input(f"Alamat baru (Enter untuk tidak mengubah): ").strip()
    
    if not name:
        name = customer['name']
    if phone == "":
        phone = customer['phone']
    if address == "":
        address = customer['address']
    
    cursor.execute('''
        UPDATE customers 
        SET name = ?, phone = ?, address = ?
        WHERE id = ?
    ''', (name, phone, address, customer_id))
    conn.commit()
    conn.close()
    
    print(f"\n✓ Data pelanggan berhasil diupdate!")
    input("Tekan Enter untuk melanjutkan...")

def delete_customer():
    """Delete customer"""
    print_header("HAPUS PELANGGAN")
    customer_id = input_int("Masukkan ID Pelanggan yang akan dihapus: ")
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM customers WHERE id = ?', (customer_id,))
    customer = cursor.fetchone()
    
    if not customer:
        print("Pelanggan tidak ditemukan!")
        conn.close()
        input("Tekan Enter untuk melanjutkan...")
        return
    
    print(f"\nPelanggan yang akan dihapus:")
    print(f"Nama: {customer['name']}")
    print(f"Telepon: {customer['phone'] or '-'}")
    
    confirm = input("\nYakin ingin menghapus? (y/n): ").strip().lower()
    if confirm == 'y':
        cursor.execute('DELETE FROM customers WHERE id = ?', (customer_id,))
        conn.commit()
        print("✓ Pelanggan berhasil dihapus!")
    else:
        print("Penghapusan dibatalkan.")
    
    conn.close()
    input("Tekan Enter untuk melanjutkan...")

def set_price():
    """Set service price per kg"""
    print_header("ATUR HARGA JASA PER KG")
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get current price
    cursor.execute('SELECT * FROM prices ORDER BY effective_date DESC LIMIT 1')
    current_price = cursor.fetchone()
    
    if current_price:
        print(f"Harga saat ini: {format_rupiah(current_price['price_per_kg'])}/kg")
        print(f"Efektif sejak: {current_price['effective_date']}")
    else:
        print("Belum ada harga yang ditetapkan.")
    
    print()
    new_price = input_float("Masukkan harga baru per kg: ")
    
    if new_price <= 0:
        print("Harga harus lebih dari 0!")
        conn.close()
        input("Tekan Enter untuk melanjutkan...")
        return
    
    cursor.execute('''
        INSERT INTO prices (price_per_kg, effective_date, created_at)
        VALUES (?, ?, ?)
    ''', (new_price, datetime.now().isoformat(), datetime.now().isoformat()))
    conn.commit()
    conn.close()
    
    print(f"\n✓ Harga baru {format_rupiah(new_price)}/kg berhasil ditetapkan!")
    input("Tekan Enter untuk melanjutkan...")

def view_reports():
    """View milling reports"""
    while True:
        print_header("LAPORAN PENGGILINGAN")
        print("1. Laporan Harian")
        print("2. Laporan Bulanan")
        print("3. Laporan Semua Transaksi")
        print("4. Statistik Keseluruhan")
        print("0. Kembali")
        
        choice = input("\nPilih menu: ")
        
        if choice == "1":
            view_daily_report()
        elif choice == "2":
            view_monthly_report()
        elif choice == "3":
            view_all_transactions()
        elif choice == "4":
            view_statistics()
        elif choice == "0":
            break
        else:
            print("Pilihan tidak valid!")

def view_daily_report():
    """View daily transaction report"""
    print_header("LAPORAN HARIAN")
    date_str = input("Masukkan tanggal (YYYY-MM-DD) atau Enter untuk hari ini: ").strip()
    
    if not date_str:
        date_str = datetime.now().strftime("%Y-%m-%d")
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT t.*, c.name as customer_name
        FROM transactions t
        JOIN customers c ON t.customer_id = c.id
        WHERE DATE(t.date) = ?
        ORDER BY t.date DESC
    ''', (date_str,))
    transactions = cursor.fetchall()
    
    total_weight = sum(t['weight_kg'] for t in transactions)
    total_cost = sum(t['total_cost'] for t in transactions)
    
    conn.close()
    
    print(f"\nTanggal: {date_str}")
    print(f"Jumlah Transaksi: {len(transactions)}")
    print(f"Total Berat: {total_weight:.2f} kg")
    print(f"Total Pendapatan: {format_rupiah(total_cost)}")
    print()
    
    if transactions:
        print(f"{'ID':<5} {'Pelanggan':<25} {'Berat (kg)':<12} {'Harga/kg':<12} {'Total':<15}")
        print_separator()
        for t in transactions:
            print(f"{t['id']:<5} {t['customer_name']:<25} {t['weight_kg']:<12.2f} {format_rupiah(t['price_per_kg']):<12} {format_rupiah(t['total_cost']):<15}")
    
    input("\nTekan Enter untuk melanjutkan...")

def view_monthly_report():
    """View monthly transaction report"""
    print_header("LAPORAN BULANAN")
    month_str = input("Masukkan bulan (YYYY-MM) atau Enter untuk bulan ini: ").strip()
    
    if not month_str:
        month_str = datetime.now().strftime("%Y-%m")
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT t.*, c.name as customer_name
        FROM transactions t
        JOIN customers c ON t.customer_id = c.id
        WHERE strftime('%Y-%m', t.date) = ?
        ORDER BY t.date DESC
    ''', (month_str,))
    transactions = cursor.fetchall()
    
    total_weight = sum(t['weight_kg'] for t in transactions)
    total_cost = sum(t['total_cost'] for t in transactions)
    
    conn.close()
    
    print(f"\nBulan: {month_str}")
    print(f"Jumlah Transaksi: {len(transactions)}")
    print(f"Total Berat: {total_weight:.2f} kg")
    print(f"Total Pendapatan: {format_rupiah(total_cost)}")
    print()
    
    if transactions:
        print(f"{'ID':<5} {'Tanggal':<12} {'Pelanggan':<25} {'Berat (kg)':<12} {'Total':<15}")
        print_separator()
        for t in transactions:
            date_only = t['date'].split('T')[0] if 'T' in t['date'] else t['date']
            print(f"{t['id']:<5} {date_only:<12} {t['customer_name']:<25} {t['weight_kg']:<12.2f} {format_rupiah(t['total_cost']):<15}")
    
    input("\nTekan Enter untuk melanjutkan...")

def view_all_transactions():
    """View all transactions"""
    print_header("SEMUA TRANSAKSI")
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT t.*, c.name as customer_name
        FROM transactions t
        JOIN customers c ON t.customer_id = c.id
        ORDER BY t.date DESC
        LIMIT 100
    ''')
    transactions = cursor.fetchall()
    conn.close()
    
    if not transactions:
        print("Belum ada transaksi.")
    else:
        print(f"{'ID':<5} {'Tanggal':<12} {'Pelanggan':<25} {'Berat (kg)':<12} {'Harga/kg':<12} {'Total':<15}")
        print_separator()
        for t in transactions:
            date_only = t['date'].split('T')[0] if 'T' in t['date'] else t['date']
            print(f"{t['id']:<5} {date_only:<12} {t['customer_name']:<25} {t['weight_kg']:<12.2f} {format_rupiah(t['price_per_kg']):<12} {format_rupiah(t['total_cost']):<15}")
    
    input("\nTekan Enter untuk melanjutkan...")

def view_statistics():
    """View overall statistics"""
    print_header("STATISTIK KESELURUHAN")
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Total transactions
    cursor.execute('SELECT COUNT(*) as count FROM transactions')
    total_transactions = cursor.fetchone()['count']
    
    # Total weight
    cursor.execute('SELECT SUM(weight_kg) as total FROM transactions')
    total_weight = cursor.fetchone()['total'] or 0
    
    # Total revenue
    cursor.execute('SELECT SUM(total_cost) as total FROM transactions')
    total_revenue = cursor.fetchone()['total'] or 0
    
    # Total customers
    cursor.execute('SELECT COUNT(*) as count FROM customers')
    total_customers = cursor.fetchone()['count']
    
    # Current price
    cursor.execute('SELECT price_per_kg FROM prices ORDER BY effective_date DESC LIMIT 1')
    current_price = cursor.fetchone()
    price = current_price['price_per_kg'] if current_price else 0
    
    conn.close()
    
    print(f"Total Pelanggan: {total_customers}")
    print(f"Total Transaksi: {total_transactions}")
    print(f"Total Berat Digiling: {total_weight:.2f} kg")
    print(f"Total Pendapatan: {format_rupiah(total_revenue)}")
    print(f"Harga Saat Ini: {format_rupiah(price)}/kg")
    
    if total_transactions > 0:
        avg_weight = total_weight / total_transactions
        avg_cost = total_revenue / total_transactions
        print(f"Rata-rata Berat per Transaksi: {avg_weight:.2f} kg")
        print(f"Rata-rata Pendapatan per Transaksi: {format_rupiah(avg_cost)}")
    
    input("\nTekan Enter untuk melanjutkan...")

def change_password(username: str):
    """Change user password"""
    print_header("UBAH PASSWORD")
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get current user data
    cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
    user = cursor.fetchone()
    
    if not user:
        print("User tidak ditemukan!")
        conn.close()
        input("Tekan Enter untuk melanjutkan...")
        return
    
    # Verify current password
    current_password = input("Masukkan password saat ini: ").strip()
    if current_password != user['password']:
        print("Password saat ini salah!")
        conn.close()
        input("Tekan Enter untuk melanjutkan...")
        return
    
    # Get new password
    new_password = input("Masukkan password baru: ").strip()
    if not new_password:
        print("Password baru tidak boleh kosong!")
        conn.close()
        input("Tekan Enter untuk melanjutkan...")
        return
    
    # Confirm new password
    confirm_password = input("Konfirmasi password baru: ").strip()
    if new_password != confirm_password:
        print("Password baru dan konfirmasi tidak cocok!")
        conn.close()
        input("Tekan Enter untuk melanjutkan...")
        return
    
    # Update password
    cursor.execute('UPDATE users SET password = ? WHERE username = ?', (new_password, username))
    conn.commit()
    conn.close()
    
    print("\n✓ Password berhasil diubah!")
    input("Tekan Enter untuk melanjutkan...")

def change_username(username: str):
    """Change username"""
    print_header("UBAH USERNAME")
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get current user data
    cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
    user = cursor.fetchone()
    
    if not user:
        print("User tidak ditemukan!")
        conn.close()
        input("Tekan Enter untuk melanjutkan...")
        return
    
    # Verify password
    password = input("Masukkan password untuk konfirmasi: ").strip()
    if password != user['password']:
        print("Password salah!")
        conn.close()
        input("Tekan Enter untuk melanjutkan...")
        return
    
    # Get new username
    new_username = input(f"Masukkan username baru (saat ini: {username}): ").strip()
    if not new_username:
        print("Username baru tidak boleh kosong!")
        conn.close()
        input("Tekan Enter untuk melanjutkan...")
        return
    
    if new_username == username:
        print("Username baru sama dengan username saat ini!")
        conn.close()
        input("Tekan Enter untuk melanjutkan...")
        return
    
    # Check if new username already exists
    cursor.execute('SELECT * FROM users WHERE username = ?', (new_username,))
    existing_user = cursor.fetchone()
    if existing_user:
        print("Username sudah digunakan oleh user lain!")
        conn.close()
        input("Tekan Enter untuk melanjutkan...")
        return
    
    # Update username
    cursor.execute('UPDATE users SET username = ? WHERE username = ?', (new_username, username))
    conn.commit()
    conn.close()
    
    print(f"\n✓ Username berhasil diubah menjadi '{new_username}'!")
    print("Anda perlu login ulang dengan username baru.")
    input("Tekan Enter untuk melanjutkan...")
    
    # Return new username so menu can update
    return new_username

