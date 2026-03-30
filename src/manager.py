from src.models import Apartment, Bill, Parameters, Tenant, Transfer, TenantSettlement



class Manager:
    def __init__(self, parameters: Parameters):
        self.parameters = parameters 

        self.apartments = {}
        self.tenants = {}
        self.transfers = []
        self.bills = []
       
        self.load_data()

    def load_data(self):
        self.apartments = Apartment.from_json_file(self.parameters.apartments_json_path)
        self.tenants = Tenant.from_json_file(self.parameters.tenants_json_path)
        self.transfers = Transfer.from_json_file(self.parameters.transfers_json_path)
        self.bills = Bill.from_json_file(self.parameters.bills_json_path)

    def check_tenants_apartment_keys(self) -> bool:
        for tenant in self.tenants.values():
            if tenant.apartment not in self.apartments:
                return False
        return True
    
    def get_apartment_costs(self, apartment_key, year = None, month = None) -> float:
        if apartment_key not in self.apartments:
            return None
        if month is not None and (month < 1 or month > 12):
            return 0.0
        
        total_cost = sum(
            bill.amount_pln for bill in self.bills 
            if bill.apartment == apartment_key 
            and (bill.settlement_year == year or year is None)
            and (bill.settlement_month == month or month is None)
        )
        return(total_cost)
        
    def get_apartment_balance(self, apartment_key: str, year: int, month: int) -> float:
        if apartment_key not in self.apartments:
            return None
        
        costs = self.get_apartment_costs(apartment_key, year, month)
        
        return 0.0 - costs
    
    def create_tenant_settlements(self, apartment_key: str, year: int, month: int) -> list[TenantSettlement]:
        keys = [k for k, v in self.tenants.items() if v.apartment == apartment_key]
        if not keys: return []

        share = self.get_apartment_costs(apartment_key, year, month) / len(keys)
        return [TenantSettlement(
            tenant=t, apartment_settlement=apartment_key, month=month, year=year,
            rent_pln=0.0, bills_pln=share, total_due_pln=share, balance_pln=-share
        ) for t in keys]