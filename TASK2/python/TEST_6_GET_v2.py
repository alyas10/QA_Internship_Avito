import requests
import pytest

URL = "https://qa-internship.avito.com"
SELLER_ID = 111111

def test_6_get_statistic_v2_by_id():
    payload = {
        "sellerID": SELLER_ID,
        "name": "Объявление для v2 статистики",
        "price": 777,
        "statistics": {
            "likes": 3,
            "viewCount": 30,
            "contacts": 1
        }
    }
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }
    create_resp = requests.post(f"{URL}/api/1/item", json=payload, headers=headers)
    assert create_resp.status_code == 200
    ad_id = create_resp.json()["id"]

    stat_v1_resp = requests.get(f"{URL}/api/1/statistic/{ad_id}", headers=headers)
    assert stat_v1_resp.status_code == 200
    stat_v1 = stat_v1_resp.json()[0]

    stat_v2_resp = requests.get(f"{URL}/api/2/statistic/{ad_id}", headers=headers)
    assert stat_v2_resp.status_code == 200
    stat_v2 = stat_v2_resp.json()[0]

    assert stat_v2["likes"] == stat_v1["likes"] == payload["statistics"]["likes"]
    assert stat_v2["viewCount"] == stat_v1["viewCount"] == payload["statistics"]["viewCount"]
    assert stat_v2["contacts"] == stat_v1["contacts"] == payload["statistics"]["contacts"]

@pytest.mark.parametrize("item_id, expected_status", [
    ("a1b2c3d4-e5f6-7890-g1h2-i3j4k5l6m7n8", 404),
    ("", 400),
    ("invalid", 400),
    ("@#$%", 400),
    ("0cd4183f-a699-4486-83f8-b513dfde4779", 404)
])
def test_get_statistic_v2_by_id_edge_cases(item_id, expected_status):
    headers = {"Accept": "application/json"}
    url = f"{URL}/api/2/statistic/{item_id}"
    resp = requests.get(url, headers=headers)
    assert resp.status_code == expected_status