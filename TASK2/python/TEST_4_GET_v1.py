import requests
import pytest

URL = "https://qa-internship.avito.com"
SELLER_ID = 111111

def test_4_get_ads_by_seller_id():

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }
    ads = []
    for i in range(2):
        payload = {
            "sellerID": SELLER_ID,
            "name": f"Объявление {i+1} продавца {SELLER_ID}",
            "price": 1000 + i * 500,
            "statistics": {
                "likes": i,
                "viewCount": i * 10,
                "contacts": i
            }
        }
        resp = requests.post(f"{URL}/api/1/item", json=payload, headers=headers)
        assert resp.status_code == 200
        ads.append(resp.json()["id"])


    resp = requests.get(f"{URL}/api/1/{SELLER_ID}/item", headers=headers)
    assert resp.status_code == 200

    result = resp.json()
    assert isinstance(result, list)
    assert len(result) >= 2


    returned_ids = {item["id"] for item in result}
    for ad_id in ads:
        assert ad_id in returned_ids


    item = result[0]
    assert "id" in item and isinstance(item["id"], str)
    assert item["sellerId"] == SELLER_ID
    assert isinstance(item["name"], str)
    assert isinstance(item["price"], int)
    assert "statistics" in item
    assert "createdAt" in item

@pytest.mark.parametrize("seller_id, expected_status", [
    (111110, 200),
    (0, 400),
    (-555, 400),
    ("abc", 400),
    ("", 400),
    ("@#$%", 400),
])
def test_get_ads_by_seller_id_edge_cases(seller_id, expected_status):
    headers = {"Accept": "application/json"}
    url = f"{URL}/api/1/{seller_id}/item"
    resp = requests.get(url, headers=headers)
    assert resp.status_code == expected_status