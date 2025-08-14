import os
import logging

def get_domain_links(domain_name_path):
    """Load domain links from a file."""
    if not os.path.exists(domain_name_path):
        raise FileNotFoundError(f"Domain file {domain_name_path} not found.")
    with open(domain_name_path, 'r', encoding='utf-8') as file:
        domains = file.readlines()
    domains_links = [f"{domain.strip()}" for domain in domains if domain.strip()]
    if not domains_links:
        logging.warning(f"No valid domains found in {domain_name_path}")
    return domains_links
import os
import asyncpg
        
async def check_article_existed_in_db(url, database_url: str):

    pool = await asyncpg.create_pool(database_url)
    async with pool.acquire() as conn:
        query = "SELECT EXISTS(SELECT 1 FROM articles WHERE url = $1)"
        result = await conn.fetchval(query, url)
        return result
    