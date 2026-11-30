from parking import ParkingLot
import pytest

def test_update_and_count():
    lot = ParkingLot(3)
    assert lot.available_count == 3
    lot.update_slot(2, True)
    assert lot.available_count == 2

def test_invalid_slot():
    lot = ParkingLot(2)
    with pytest.raises(IndexError):
        lot.update_slot(3, True)
