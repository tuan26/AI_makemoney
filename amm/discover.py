"""Phát hiện cơ hội từ API công khai. Phần mạng tách khỏi phần phân tích để kiểm thử được."""
import json
import re
import urllib.parse
import urllib.request
from collections import defaultdict
from statistics import median

# Từ quá chung, không mô tả một nhu cầu.
STOP = set("""a an and any api apify actor actors ai all best bulk by cheap checker crawler data downloader
extract extractor fast finder for free from full get in info mcp monitor no of on online or pro results scrape
scraper scraping search server simple the to tool tracker ultimate via with your you new cost low cookies login
without pay per result url urls website web site sites export json csv details profile page pages list
advanced unlimited easy automation reviews review leads lead email emails""".split())
# Nguồn có rủi ro điều khoản hoặc dữ liệu cá nhân: loại trước khi chấm điểm.
RISKY = set("""linkedin instagram facebook tiktok twitter threads snapchat whatsapp telegram reddit youtube
google maps amazon meta x pinterest tinder onlyfans phone contact contacts people person followers comments
zillow indeed glassdoor airbnb booking tripadvisor ebay walmart shopee trustpilot crunchbase apollo truecaller
douyin rednote xiaohongshu osint skip casino betting adult discord spotify netflix quora medium yelp skool upwork fiverr""".split())


def get_json(url, headers=None, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": "amm-research/1.0", **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def fetch_store(pages=20, size=1000, get=get_json):
    items = []
    for page in range(pages):
        q = urllib.parse.urlencode({"limit": size, "offset": page * size, "sortBy": "popularity"})
        batch = get(f"https://api.apify.com/v2/store?{q}")["data"]["items"]
        items += batch
        if not batch:
            break
    return list({f"{i['username']}/{i['name']}": i for i in items}.values())


def words(text):
    return [w for w in re.findall(r"[a-z][a-z0-9]+", text.lower()) if w not in STOP]


def users30(item):
    return (item.get("stats") or {}).get("totalUsers30Days") or 0


def niches(items, min_actors=3, min_users=60):
    """Gom Actor theo cặp từ trong tiêu đề, đo cầu (người dùng 30 ngày) so với cung.

    `typical` là trung vị người dùng của các Actor KHÔNG đứng đầu: người mới có thể kỳ vọng
    mức này, không phải mức của người dẫn đầu.
    """
    groups = defaultdict(dict)
    for item in items:
        ws = words(item.get("title") or item["name"])
        for term in {" ".join(p) for p in zip(ws, ws[1:]) if p[0] != p[1]}:
            groups[term][f"{item['username']}/{item['name']}"] = item
    out = []
    for term, members in groups.items():
        ranked = sorted(members.values(), key=users30, reverse=True)
        total = sum(map(users30, ranked))
        authors = {i["username"] for i in ranked}
        if len(ranked) < min_actors or len(authors) < min_actors or total < min_users:
            continue
        typical = median(map(users30, ranked[1:]))
        paid = sum((i.get("currentPricingInfo") or {}).get("pricingModel") not in (None, "FREE") for i in ranked)
        out.append({
            "id": f"apify:{term}", "source": "apify", "name": term,
            "actors": len(ranked), "users30": total, "typical": typical,
            "top_share": round(users30(ranked[0]) / total, 2), "paid_share": round(paid / len(ranked), 2),
            "score": round(typical * (1 - users30(ranked[0]) / total) * (paid / len(ranked)), 2),
            "blocked": "rủi ro điều khoản/dữ liệu cá nhân" if RISKY & set(term.split()) else None,
            "examples": [f"{i['username']}/{i['name']}" for i in ranked[:3]],
        })
    return sorted(out, key=lambda n: (-n["score"], n["name"]))


def probe(query, get=get_json):
    """Đo một ngách trước khi xây: người mới (hạng 10, 25, trung vị) có khách không?

    Chỉ tính Actor có đủ các từ của truy vấn trong tên, vì tìm kiếm của Apify trả nhiều kết quả
    lạc đề. API trả tối đa 100 kết quả, nên ngách rất đông có thể bị đếm thiếu.
    """
    q = urllib.parse.urlencode({"search": query, "limit": 100})
    need = query.lower().split()
    items = [i for i in get(f"https://api.apify.com/v2/store?{q}")["data"]["items"]
             if all(w in f"{i.get('title')} {i['name']}".lower() for w in need)]
    items.sort(key=users30, reverse=True)
    counts = [users30(i) for i in items]
    return {
        "query": query, "found": len(items), "rank10": counts[9] if len(counts) > 9 else 0,
        "rank25": counts[24] if len(counts) > 24 else 0, "median": median(counts) if counts else 0,
        "top": [f"{users30(i)} {i['username']}/{i['name']}" for i in items[:10]],
    }
