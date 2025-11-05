from database import get_db_connection
from utils import format_rupiah, print_header, print_separator, input_float, input_int
from datetime import datetime

def input_transaction(operator_name: str):
    """Input new milling transaction"""
    print_header("INPUT TRANSAKSI PENGGILINGAN")
    
    # Search customer first
    keyword = input("Cari petani (nama atau telepon): ").strip()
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
    
    if not customers:
        print("Petani tidak ditemukan!")
        conn.close()
        input("Tekan Enter untuk melanjutkan...")
        return
    
    if len(customers) > 1:
        print("\nDitemukan beberapa petani:")
        print(f"{'ID':<5} {'Nama':<25} {'Telepon':<15}")
        print_separator()
        for customer in customers:
            print(f"{customer['id']:<5} {customer['name']:<25} {customer['phone'] or '-':<15}")
        print()
        customer_id = input_int("Pilih ID Petani: ")
    else:
        customer = customers[0]
        print(f"\nPetani ditemukan: {customer['name']}")
        customer_id = customer['id']
    
    # Verify customer exists
    cursor.execute('SELECT * FROM customers WHERE id = ?', (customer_id,))
    customer = cursor.fetchone()
    if not customer:
        print("ID Petani tidak valid!")
        conn.close()
        input("Tekan Enter untuk melanjutkan...")
        return
    
    # Get current price
    cursor.execute('SELECT * FROM prices ORDER BY effective_date DESC LIMIT 1')
    current_price = cursor.fetchone()
    if not current_price:
        print("Harga belum ditetapkan! Silakan hubungi admin.")
        conn.close()
        input("Tekan Enter untuk melanjutkan...")
        return
    
    price_per_kg = current_price['price_per_kg']
    print(f"\nHarga saat ini: {format_rupiah(price_per_kg)}/kg")
    
    # Get weight
    weight_kg = input_float("Masukkan berat gabah (kg): ")
    if weight_kg <= 0:
        print("Berat harus lebih dari 0!")
        conn.close()
        input("Tekan Enter untuk melanjutkan...")
        return
    
    # Calculate total cost
    total_cost = weight_kg * price_per_kg
    
    print(f"\nRincian Transaksi:")
    print(f"Petani: {customer['name']}")
    print(f"Berat: {weight_kg:.2f} kg")
    print(f"Harga per kg: {format_rupiah(price_per_kg)}")
    print(f"Total Biaya: {format_rupiah(total_cost)}")
    
    confirm = input("\nSimpan transaksi? (y/n): ").strip().lower()
    if confirm == 'y':
        cursor.execute('''
            INSERT INTO transactions 
            (customer_id, weight_kg, price_per_kg, total_cost, date, operator_name, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (customer_id, weight_kg, price_per_kg, total_cost, 
              datetime.now().isoformat(), operator_name, datetime.now().isoformat()))
        conn.commit()
        print("\n✓ Transaksi berhasil disimpan!")
    else:
        print("Transaksi dibatalkan.")
    
    conn.close()
    input("Tekan Enter untuk melanjutkan...")

def search_farmers():
    """Search farmers"""
    print_header("CARI PETANI")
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
        print("Petani tidak ditemukan.")
    else:
        print(f"\n{'ID':<5} {'Nama':<25} {'Telepon':<15} {'Alamat':<30}")
        print_separator()
        for customer in customers:
            print(f"{customer['id']:<5} {customer['name']:<25} {customer['phone'] or '-':<15} {customer['address'] or '-':<30}")
    
    input("\nTekan Enter untuk melanjutkan...")

def view_transaction_history():
    """View transaction history"""
    while True:
        print_header("RIWAYAT TRANSAKSI")
        print("1. Riwayat Transaksi Hari Ini")
        print("2. Riwayat Transaksi Petani")
        print("3. Riwayat Semua Transaksi")
        print("0. Kembali")
        
        choice = input("\nPilih menu: ")
        
        if choice == "1":
            view_today_transactions()
        elif choice == "2":
            view_customer_transactions()
        elif choice == "3":
            view_all_history()
        elif choice == "0":
            break
        else:
            print("Pilihan tidak valid!")

def view_today_transactions():
    """View today's transactions"""
    print_header("TRANSAKSI HARI INI")
    today = datetime.now().strftime("%Y-%m-%d")
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT t.*, c.name as customer_name
        FROM transactions t
        JOIN customers c ON t.customer_id = c.id
        WHERE DATE(t.date) = ?
        ORDER BY t.date DESC
    ''', (today,))
    transactions = cursor.fetchall()
    
    total_weight = sum(t['weight_kg'] for t in transactions)
    total_cost = sum(t['total_cost'] for t in transactions)
    
    conn.close()
    
    print(f"Tanggal: {today}")
    print(f"Jumlah Transaksi: {len(transactions)}")
    print(f"Total Berat: {total_weight:.2f} kg")
    print(f"Total Pendapatan: {format_rupiah(total_cost)}")
    print()
    
    if transactions:
        print(f"{'ID':<5} {'Waktu':<10} {'Pelanggan':<25} {'Berat (kg)':<12} {'Total':<15}")
        print_separator()
        for t in transactions:
            time_only = t['date'].split('T')[1][:5] if 'T' in t['date'] else t['date']
            print(f"{t['id']:<5} {time_only:<10} {t['customer_name']:<25} {t['weight_kg']:<12.2f} {format_rupiah(t['total_cost']):<15}")
    else:
        print("Belum ada transaksi hari ini.")
    
    input("\nTekan Enter untuk melanjutkan...")

def view_customer_transactions():
    """View transaction history for a specific customer"""
    print_header("RIWAYAT TRANSAKSI PETANI")
    keyword = input("Cari petani (nama atau telepon): ").strip()
    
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
    
    if not customers:
        print("Petani tidak ditemukan!")
        conn.close()
        input("Tekan Enter untuk melanjutkan...")
        return
    
    if len(customers) > 1:
        print("\nDitemukan beberapa petani:")
        print(f"{'ID':<5} {'Nama':<25} {'Telepon':<15}")
        print_separator()
        for customer in customers:
            print(f"{customer['id']:<5} {customer['name']:<25} {customer['phone'] or '-':<15}")
        print()
        customer_id = input_int("Pilih ID Petani: ")
    else:
        customer = customers[0]
        customer_id = customer['id']
    
    cursor.execute('''
        SELECT t.*, c.name as customer_name
        FROM transactions t
        JOIN customers c ON t.customer_id = c.id
        WHERE t.customer_id = ?
        ORDER BY t.date DESC
    ''', (customer_id,))
    transactions = cursor.fetchall()
    
    total_weight = sum(t['weight_kg'] for t in transactions)
    total_cost = sum(t['total_cost'] for t in transactions)
    
    conn.close()
    
    if transactions:
        customer_name = transactions[0]['customer_name']
        print(f"\nRiwayat Transaksi: {customer_name}")
        print(f"Jumlah Transaksi: {len(transactions)}")
        print(f"Total Berat: {total_weight:.2f} kg")
        print(f"Total Biaya: {format_rupiah(total_cost)}")
        print()
        print(f"{'ID':<5} {'Tanggal':<12} {'Berat (kg)':<12} {'Harga/kg':<12} {'Total':<15}")
        print_separator()
        for t in transactions:
            date_only = t['date'].split('T')[0] if 'T' in t['date'] else t['date']
            print(f"{t['id']:<5} {date_only:<12} {t['weight_kg']:<12.2f} {format_rupiah(t['price_per_kg']):<12} {format_rupiah(t['total_cost']):<15}")
    else:
        print("Belum ada transaksi untuk petani ini.")
    
    input("\nTekan Enter untuk melanjutkan...")

def view_all_history():
    """View all transaction history"""
    print_header("SEMUA RIWAYAT TRANSAKSI")
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT t.*, c.name as customer_name
        FROM transactions t
        JOIN customers c ON t.customer_id = c.id
        ORDER BY t.date DESC
        LIMIT 50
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

