import asyncio
from script_crawl.fireant import visit_link_fireant
from utils import get_domain_links

async def main(db_url):
    urls = get_domain_links("./domain_links/fireant.txt")
    data = []
    for url in urls:
        articles = await visit_link_fireant(url, db_url)
        data.extend(articles)
    return data
import json
if __name__ == "__main__":
    result = asyncio.run(main())
    print(json.dumps(result, ensure_ascii=False))