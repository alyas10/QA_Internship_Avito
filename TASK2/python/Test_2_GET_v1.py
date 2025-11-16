import requests
import pytest

URL = "https://qa-internship.avito.com"
SELLER_ID = 111111


def test_2_get_ad_by_id():
    payload = {
        "sellerID": SELLER_ID,
        "name": "Тестовое объявление для GET",
        "price": 2000,
        "statistics": {
            "likes": 1,
            "viewCount": 10,
            "contacts": 2
        }
    }
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }
    create_resp = requests.post(f"{URL}/api/1/item", json=payload, headers=headers)
    assert create_resp.status_code == 200
    ad_data = create_resp.json()
    ad_id = ad_data["id"]

    get_resp = requests.get(f"{URL}/api/1/item/{ad_id}", headers=headers)
    assert get_resp.status_code == 200

    result = get_resp.json()

    assert isinstance(result, list)
    assert len(result) == 1
    item = result[0]

    assert item["id"] == ad_id
    assert item["sellerId"] == SELLER_ID
    assert item["name"] == payload["name"]
    assert item["price"] == payload["price"]
    assert item["statistics"]["likes"] == payload["statistics"]["likes"]
    assert item["statistics"]["viewCount"] == payload["statistics"]["viewCount"]
    assert item["statistics"]["contacts"] == payload["statistics"]["contacts"]
    assert "createdAt" in item


@pytest.mark.parametrize("item_id, expected_status", [
    ("0cd4183f-a699-4486-83f8-b513dfde477a", 200),
    (None, 400),
    (-1, 400),
    ("@#$%", 400),
    ("0cd4183f-a699-4486-83f8-b513dfde4779", 404)
])
def test_get_ad_by_id_edge_cases(item_id, expected_status):
    headers = {"Accept": "application/json"}
    if item_id is None:
        url = f"{URL}/api/1/item/"
    else:
        url = f"{URL}/api/1/item/{item_id}"
    resp = requests.get(url, headers=headers)
    assert resp.status_code == expected_status