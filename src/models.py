from dataclasses import dataclass


@dataclass
class Transaction:
   transaction_id: str
   amount: float 
   email: str
   status: str
   raw_data: dict
   
   