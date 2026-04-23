import json

with open('amazon_products_local.json', 'r', encoding='utf-8') as f:
    products = json.load(f)

urls = [p['url'] for p in products if p.get('url')]
print(json.dumps(urls, indent=2))
