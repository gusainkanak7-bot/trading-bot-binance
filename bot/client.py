from binance.client import Client

def get_client():
    client = Client("demo_key", "demo_secret")
    return client