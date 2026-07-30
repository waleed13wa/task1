# تسليم اليوم الرابع - Prompting Techniques

## 1. الأمر الموجه للذكاء الاصطناعي (Prompt)
Role: Senior Python Developer
Task: Parse Steam Wishlist HTML and extract discounted games.
Techniques used: Chain of Thought, Decomposition, Few-shot.

## 2. الكود الناتج من الذكاء الاصطناعي (wishlist_parser.py)

```python
import re
import json

def clean_price(price_str):
    if not price_str:
        return None
    cleaned = price_str.replace(',', '.')
    match = re.search(r'(\d+(?:\.\d+)?)', cleaned)
    return float(match.group(1)) if match else None

def parse_steam_wishlist(html_content):
    games = []
    match = re.search(r'g_rgWishlist\s*=\s*(\[.*?\]|\{.*?\});', html_content, re.DOTALL)
    if match:
        try:
            data = json.loads(match.group(1))
            items = data if isinstance(data, list) else data.values()
            for item in items:
                subs = item.get('subs', [])
                if subs and subs[0].get('discount_pct', 0) > 0:
                    games.append({
                        "title": item.get('name'),
                        "discount": subs[0].get('discount_pct')
                    })
        except:
            pass
    return games