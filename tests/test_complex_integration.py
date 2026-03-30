from src.models import Apartment
from src.manager import Manager
from src.models import Parameters

def test_get_aprtment_costs():
    parameters = Parameters()
    manager = Manager(parameters)
    assert manager.get_apartment_costs('apart-polanka', 2025, 1) == 910.0
    assert manager.get_apartment_costs('apart-polanka', 2025, 0) == 0.0
    assert manager.get_apartment_costs('A1', 2025, 1) == None
