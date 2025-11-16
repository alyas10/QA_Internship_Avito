import requests
import pytest

URL = "https://qa-internship.avito.com"
SELLER_ID = 111111

def test_5_delete_ad_by_id():
    payload = {
        "sellerID": SELLER_ID,
        "name": "Объявление на удаление",
        "price": 500,
        "statistics": {
            "likes": 0,
            "viewCount": 0,
            "contacts": 0
        }
    }
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }
    create_resp = requests.post(f"{URL}/api/1/item", json=payload, headers=headers)
    assert create_resp.status_code == 200
    ad_id = create_resp.json()["id"]

    get_before = requests.get(f"{URL}/api/1/item/{ad_id}", headers=headers)
    assert get_before.status_code == 200

    delete_resp = requests.delete(f"{URL}/api/2/item/{ad_id}", headers=headers)
    assert delete_resp.status_code == 200

    get_after = requests.get(f"{URL}/api/1/item/{ad_id}", headers=headers)
    assert get_after.status_code == 404

@pytest.mark.parametrize("item_id, expected_status", [
    ("a1b2c3d4-e5f6-7890-g1h2-i3j4k5l6m7n8", 404),
    ("", 400),
    ("invalid", 400),
    ("@#$%", 400),
    ("0cd4183f-a699-4486-83f8-b513dfde4779", 404)
])
def test_delete_ad_by_id_edge_cases(item_id, expected_status):
    headers = {"Accept": "application/json"}
    url = f"{URL}/api/2/item/{item_id}"
    resp = requests.delete(url, headers=headers)
    assert resp.status_code == expected_status