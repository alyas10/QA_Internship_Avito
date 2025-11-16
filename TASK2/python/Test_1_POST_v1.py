import requests
import pytest
import re
import random

URL = "https://qa-internship.avito.com"

SELLER_ID = 111111
#SELLER_ID = random.randint(111111, 999999)

def test_1_create_ad():
    payload = {
        "sellerID": SELLER_ID,
        "name": "Тестовое объявление для POST",
        "price": 1000,
        "statistics": {
            "likes": 10,
            "viewCount": 100,
            "contacts": 5
        }
    }

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }

    resp = requests.post(f"{URL}/api/1/item", json=payload, headers=headers)

    assert resp.status_code == 200

    data = resp.json()

    assert "id" in data and isinstance(data["id"], str) and data["id"]
    assert data["sellerId"] == payload["sellerID"]
    assert data["name"] == payload["name"]
    assert data["price"] == payload["price"]
    assert "statistics" in data
    stat = data["statistics"]
    assert stat["likes"] == payload["statistics"]["likes"]
    assert stat["viewCount"] == payload["statistics"]["viewCount"]
    assert stat["contacts"] == payload["statistics"]["contacts"]
    assert "createdAt" in data and isinstance(data["createdAt"], str)
    assert re.match(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}", data["createdAt"])