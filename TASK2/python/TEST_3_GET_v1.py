import requests
import pytest
import random

URL = "https://qa-internship.avito.com"
SELLER_ID = 111111


def test_3_get_statistic_by_id():
    payload = {
        "sellerID": SELLER_ID,
        "name": "Тестовое объявление для статистики",
        "price": 3000,
        "statistics": {
            "likes": 5,
            "viewCount": 50,
            "contacts": 3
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

    stat_resp = requests.get(f"{URL}/api/1/statistic/{ad_id}", headers=headers)
    assert stat_resp.status_code == 200

    result = stat_resp.json()

    assert isinstance(result, list)
    assert len(result) == 1
    stat = result[0]

    assert stat["likes"] == payload["statistics"]["likes"]
    assert stat["viewCount"] == payload["statistics"]["viewCount"]
    assert stat["contacts"] == payload["statistics"]["contacts"]


@pytest.mark.parametrize("item_id, expected_status", [
    ("a1b2c3d4-e5f6-7890-g1h2-i3j4k5l6m7n8", 404),
    ("", 400),
    ("not-a-uuid", 400),
    ("@#$%", 400),
    ("0cd4183f-a699-4486-83f8-b513dfde4779", 404)
])
def test_get_statistic_by_id_edge_cases(item_id, expected_status):
    headers = {"Accept": "application/json"}
    if item_id is None:
        url = f"{URL}/api/1/statistic/"
    else:
        url = f"{URL}/api/1/statistic/{item_id}"
    resp = requests.get(url, headers=headers)
    assert resp.status_code == expected_status