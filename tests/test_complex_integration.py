from src.models import Bill
from src.manager import Manager
from src.models import Parameters
from src.models import Apartment, Tenant

def test_get_aprtment_costs():
    parameters = Parameters()
    manager = Manager(parameters)
    assert manager.get_apartment_costs('apart-polanka', 2025, 1) == 910.0
    assert manager.get_apartment_costs('apart-polanka', 2025, 0) == 0.0
    assert manager.get_apartment_costs('apart-polanka', 2025, 25) == 0.0
    assert manager.get_apartment_costs('A1', 2025, 1) == None

def test_apartment_costs_with_optional_parameters():
    manager = Manager(Parameters())
    manager.bills.append(Bill(
        apartment='apart-polanka',
        date_due='2025-03-15',
        settlement_year=2025,
        settlement_month=2,
        amount_pln=1250.0,
        type='rent'
    ))

    manager.bills.append(Bill(
        apartment='apart-polanka',
        date_due='2024-03-15',
        settlement_year=2024,
        settlement_month=2,
        amount_pln=1150.0,
        type='rent'
    ))

    manager.bills.append(Bill(
        apartment='apart-polanka',
        date_due='2024-02-02',
        settlement_year=2024,
        settlement_month=1,
        amount_pln=222.0,
        type='electricity'
    ))

    costs = manager.get_apartment_costs('apartment-1', 2024, 1)
    assert costs is None

    costs = manager.get_apartment_costs('apart-polanka', 2024, 3)
    assert costs == 0.0

    costs = manager.get_apartment_costs('apart-polanka', 2024, 1)
    assert costs == 222.0

    costs = manager.get_apartment_costs('apart-polanka', 2025, 1)
    assert costs == 910.0
    
    costs = manager.get_apartment_costs('apart-polanka', 2024)
    assert costs == 1372.0

    costs = manager.get_apartment_costs('apart-polanka')
    assert costs == 3532.0

def test_get_apartment_balance():
    manager = Manager(Parameters())
    
    manager.apartments['apart-polanka'] = Apartment(
        key='apart-polanka', 
        name='Polanka', 
        location='Polanka 3a', 
        area_m2=65, 
        rooms={}
    )

    manager.bills.append(Bill(
        apartment='apart-polanka',
        date_due='2025-03-15',
        settlement_year=2025,
        settlement_month=2,
        amount_pln=1250.0,
        type='rent'
    ))

    manager.bills.append(Bill(
        apartment='apart-polanka',
        date_due='2024-03-15',
        settlement_year=2024,
        settlement_month=2,
        amount_pln=1150.0,
        type='rent'
    ))

    manager.bills.append(Bill(
        apartment='apart-polanka',
        date_due='2024-02-02',
        settlement_year=2024,
        settlement_month=1,
        amount_pln=222.0,
        type='electricity'
    ))

    assert manager.get_apartment_balance('apart-polanka', 2025, 1) == -910.0
    assert manager.get_apartment_balance('apart-polanka', 2025, 2) == -1250.0
    assert manager.get_apartment_balance('apart-polanka', 2024, 2) == -1150.0
    assert manager.get_apartment_balance('apart-polanka', 2024, 1) == -222.0
    assert manager.get_apartment_balance('apart-polanka', 2025, 3) == 0.0
    assert manager.get_apartment_balance('non-existent', 2025, 2) is None
    assert manager.get_apartment_balance('apart-polanka', 2023, 12) == 0.0
    assert manager.get_apartment_balance('apart-polanka', 2025, 1) != 0
    assert manager.get_apartment_balance('apart-polanka', 2025, 1) < 0
    assert manager.get_apartment_balance('wrong-key', 2024, 1) is None

def test_create_tenant_settlements():
    manager = Manager(Parameters())
    res = manager.create_tenant_settlements('apart-polanka', 2025, 1)

    assert len(res) == 3
    assert res[0].bills_pln == 910.0 / 3
    assert res[0].total_due_pln == res[0].bills_pln
    assert res[0].balance_pln == -res[0].bills_pln
    assert res[0].tenant == 'tenant-1'
    assert res[1].tenant == 'tenant-2'
    assert res[2].tenant == 'tenant-3'
    assert res[0].year == 2025 and res[0].month == 1
    assert manager.create_tenant_settlements('non-existent', 2025, 1) == []
    assert isinstance(res, list)