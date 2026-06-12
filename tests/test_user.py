from services.storage import load_data

def test_data_has_users():
    data = load_data()
    assert "users" in data