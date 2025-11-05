from datetime import datetime
from typing import Optional

class Customer:
    def __init__(self, id: Optional[int], name: str, phone: str = "", address: str = "", created_at: str = ""):
        self.id = id
        self.name = name
        self.phone = phone
        self.address = address
        self.created_at = created_at or datetime.now().isoformat()
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'phone': self.phone,
            'address': self.address,
            'created_at': self.created_at
        }

class Price:
    def __init__(self, id: Optional[int], price_per_kg: float, effective_date: str = "", created_at: str = ""):
        self.id = id
        self.price_per_kg = price_per_kg
        self.effective_date = effective_date or datetime.now().isoformat()
        self.created_at = created_at or datetime.now().isoformat()
    
    def to_dict(self):
        return {
            'id': self.id,
            'price_per_kg': self.price_per_kg,
            'effective_date': self.effective_date,
            'created_at': self.created_at
        }

class Transaction:
    def __init__(self, id: Optional[int], customer_id: int, weight_kg: float, 
                 price_per_kg: float, total_cost: float, date: str = "", 
                 operator_name: str = "", created_at: str = ""):
        self.id = id
        self.customer_id = customer_id
        self.weight_kg = weight_kg
        self.price_per_kg = price_per_kg
        self.total_cost = total_cost
        self.date = date or datetime.now().isoformat()
        self.operator_name = operator_name
        self.created_at = created_at or datetime.now().isoformat()
    
    def to_dict(self):
        return {
            'id': self.id,
            'customer_id': self.customer_id,
            'weight_kg': self.weight_kg,
            'price_per_kg': self.price_per_kg,
            'total_cost': self.total_cost,
            'date': self.date,
            'operator_name': self.operator_name,
            'created_at': self.created_at
        }

