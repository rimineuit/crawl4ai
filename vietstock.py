import asyncio
from script_crawl.vietstock import visit_link_vietstock
from utils import get_domain_links
import sys
async def main(db_url):
    urls = get_domain_links("./domain_links/vietstock.txt")
    data = []
    for url in urls:
        articles = await visit_link_vietstock(url, db_url)  # truyền context hoặc browser tùy bạn thiết kế
        data.extend(articles)
    return data
import json
if __name__ == "__main__":
    db_url = sys.argv[1] if len(sys.argv) > 1 else None
    result = asyncio.run(main(db_url))
    print(json.dumps(result, ensure_ascii=False))