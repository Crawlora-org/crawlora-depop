import os

from crawlora_depop import DepopClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with DepopClient(api_key=api_key) as client:
    search = client.search(query='denim jacket')
    print('search', search)
    categories = client.categories()
    print('categories', categories)
