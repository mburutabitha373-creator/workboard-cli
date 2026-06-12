from services.storage import load_data

def test_load_data():
    data = load_data()
    assert "users" in data