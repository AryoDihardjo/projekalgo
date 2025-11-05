def format_rupiah(amount: float) -> str:
    """Format number as Rupiah currency"""
    return f"Rp {amount:,.0f}".replace(',', '.')

def clear_screen():
    """Clear terminal screen"""
    import os
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(title: str):
    """Print formatted header"""
    print("\n" + "="*50)
    print(f"  {title}")
    print("="*50 + "\n")

def print_separator():
    """Print separator line"""
    print("-"*50)

def input_float(prompt: str, default: float = None) -> float:
    """Get float input with validation"""
    while True:
        try:
            value = input(prompt)
            if default is not None and value == "":
                return default
            return float(value)
        except ValueError:
            print("Input tidak valid. Masukkan angka!")

def input_int(prompt: str, default: int = None) -> int:
    """Get integer input with validation"""
    while True:
        try:
            value = input(prompt)
            if default is not None and value == "":
                return default
            return int(value)
        except ValueError:
            print("Input tidak valid. Masukkan angka bulat!")

