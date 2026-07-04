import requests
import os
import re

SERPAPI_KEY = os.getenv("SERPAPI_KEY")


# =========================================================
# TRUSTED DOMAINS
# =========================================================
PATENT_DOMAINS = [
    "patents.google.com",
    "uspto.gov",
    "wipo.int",
    "worldwide.espacenet.com",
    "patents.justia.com",
    "freepatentsonline.com",
    "patentscope.wipo.int"
]

RESEARCH_DOMAINS = [
    "pubmed.ncbi.nlm.nih.gov",
    "arxiv.org",
    "ieeexplore.ieee.org",
    "sciencedirect.com",
    "springer.com",
    "nature.com",
    "researchgate.net",
    "semanticscholar.org",
    "academia.edu"
]

PRODUCT_DOMAINS = [
    "amazon.com",
    "flipkart.com",
    "alibaba.com",
    "apple.com",
    "samsung.com",
    "whoop.com",
    "garmin.com",
    "walmart.com",
    "bestbuy.com"
]


# =========================================================
# SERP SEARCH FUNCTION
# =========================================================
def serp_search(query, num_results=20):
    """Perform search using SerpAPI"""
    if not SERPAPI_KEY:
        print("Warning: SERPAPI_KEY not set")
        return []
    
    url = "https://serpapi.com/search"

    params = {
        "engine": "google",
        "q": query,
        "api_key": SERPAPI_KEY,
        "num": num_results
    }

    try:
        res = requests.get(url, params=params, timeout=30)
        data = res.json()

        results = []

        for r in data.get("organic_results", []):
            results.append({
                "title": r.get("title", ""),
                "link": r.get("link", ""),
                "snippet": r.get("snippet", "")
            })

        return results

    except Exception as e:
        print("SERP API Error:", str(e))
        return []


# =========================================================
# ENHANCED PATENT SEARCH WITH MULTIPLE QUERIES
# =========================================================
def search_patents(title, category, desc):
    """Search for patents with multiple query strategies"""
    
    # Create multiple search queries for better results
    queries = []
    
    # Query 1: Title + Description focused
    queries.append(f"{title} {desc} patent")
    
    # Query 2: Technology/Category focused
    queries.append(f"{category} technology patent invention")
    
    # Query 3: Key terms from description (first 100 chars)
    key_terms = desc[:100] if len(desc) > 100 else desc
    queries.append(f"{key_terms} patent")
    
    # Query 4: Title focused only
    queries.append(f"{title} patent")
    
    # Query 5: Broader search with category
    queries.append(f"{category} innovation patent application")
    
    all_patents = []
    seen_links = set()
    
    for query in queries:
        patent_query = f"{query} site:patents.google.com OR site:uspto.gov"
        patents_raw = serp_search(patent_query, 15)
        patents = filter_domains(patents_raw, PATENT_DOMAINS)
        
        # Add unique patents
        for patent in patents:
            if patent["link"] not in seen_links:
                seen_links.add(patent["link"])
                all_patents.append(patent)
        
        # Stop if we have enough patents
        if len(all_patents) >= 15:
            break
    
    # Remove duplicates
    all_patents = remove_duplicates(all_patents)
    all_patents = enrich_patents(all_patents)
    
    # Score patents by relevance to title and description
    for patent in all_patents:
        relevance_score = 0
        title_lower = title.lower()
        desc_lower = desc.lower()
        patent_title_lower = patent["title"].lower()
        patent_snippet_lower = patent.get("snippet", "").lower()
        
        # Check title match
        if title_lower in patent_title_lower:
            relevance_score += 30
        elif any(word in patent_title_lower for word in title_lower.split()[:3]):
            relevance_score += 15
        
        # Check description keywords match
        desc_keywords = desc_lower.split()[:10]
        for keyword in desc_keywords:
            if len(keyword) > 3 and keyword in patent_snippet_lower:
                relevance_score += 5
        
        # Check category match
        if category.lower() in patent_title_lower or category.lower() in patent_snippet_lower:
            relevance_score += 10
        
        patent["relevance_score"] = relevance_score
    
    # Sort by relevance score
    all_patents.sort(key=lambda x: x.get("relevance_score", 0), reverse=True)
    
    return all_patents[:10]


# =========================================================
# DOMAIN FILTERING
# =========================================================
def filter_domains(results, allowed_domains):
    filtered = []

    for item in results:
        link = item["link"]

        if any(domain in link for domain in allowed_domains):
            filtered.append(item)

    return filtered


# =========================================================
# REMOVE DUPLICATES
# =========================================================
def remove_duplicates(results):
    seen = set()
    unique = []

    for item in results:
        if item["link"] not in seen:
            unique.append(item)
            seen.add(item["link"])

    return unique


# =========================================================
# EXTRACT PATENT ID
# =========================================================
def extract_patent_id(link):
    patterns = [
        r'/patent/([A-Z0-9]+)',
        r'US-([A-Z0-9]+)-',
        r'/([A-Z]{2}[0-9]{7})',
        r'patent/([A-Z0-9]{7,})'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, link, re.I)
        if match:
            return match.group(1)
    return "N/A"


# =========================================================
# EXTRACT DOI
# =========================================================
def extract_doi(text):
    match = re.search(r'10\.\d{4,9}/[-._;()/:A-Z0-9]+', text, re.I)
    if match:
        return match.group(0)
    return None


# =========================================================
# EXTRACT PRODUCT SKU / ASIN
# =========================================================
def extract_sku(link):
    amazon_match = re.search(r'/dp/([A-Z0-9]{10})', link)
    if amazon_match:
        return amazon_match.group(1)
    
    amazon_match2 = re.search(r'/product/([A-Z0-9]{10})', link)
    if amazon_match2:
        return amazon_match2.group(1)

    sku_match = re.search(r'sku=([A-Z0-9\-]+)', link, re.I)
    if sku_match:
        return sku_match.group(1)
        
    walmart_match = re.search(r'/ip/([A-Z0-9]+)', link)
    if walmart_match:
        return walmart_match.group(1)

    return "N/A"


# =========================================================
# ENRICH RESULTS
# =========================================================
def enrich_patents(results):
    for item in results:
        item["patent_id"] = extract_patent_id(item["link"])
    return results


def enrich_research(results):
    for item in results:
        doi = extract_doi(item["snippet"] + " " + item["title"])
        item["doi"] = doi if doi else "N/A"
    return results


def enrich_products(results):
    for item in results:
        item["sku"] = extract_sku(item["link"])
    return results


# =========================================================
# MAIN RETRIEVER
# =========================================================
def retrieve_sources(title, category, desc):
    """Main function to retrieve all sources"""
    
    if not title or not desc:
        return {
            "patents": [],
            "research": [],
            "ecommerce": []
        }
    
    # --------------------------------------------
    # PATENTS - Enhanced search
    # --------------------------------------------
    patents = search_patents(title, category, desc)
    
    # If no patents found, try even broader search
    if not patents:
        broad_query = f"{category} innovation technology"
        patents_raw = serp_search(broad_query, 20)
        patents = filter_domains(patents_raw, PATENT_DOMAINS)
        patents = remove_duplicates(patents)
        patents = enrich_patents(patents)[:10]

    # --------------------------------------------
    # RESEARCH
    # --------------------------------------------
    research_queries = [
        f"{title} {desc} research paper",
        f"{category} study research",
        f"{desc[:100]} scientific paper"
    ]
    
    all_research = []
    seen_research = set()
    
    for query in research_queries:
        research_raw = serp_search(query, 15)
        research = filter_domains(research_raw, RESEARCH_DOMAINS)
        
        for item in research:
            if item["link"] not in seen_research:
                seen_research.add(item["link"])
                all_research.append(item)
        
        if len(all_research) >= 10:
            break
    
    research = remove_duplicates(all_research)
    research = enrich_research(research)[:10]

    # --------------------------------------------
    # PRODUCTS
    # --------------------------------------------
    product_queries = [
        f"{title} product",
        f"{category} device",
        f"{desc[:100]} buy"
    ]
    
    all_products = []
    seen_products = set()
    
    for query in product_queries:
        ecommerce_raw = serp_search(query, 15)
        ecommerce = filter_domains(ecommerce_raw, PRODUCT_DOMAINS)
        
        for item in ecommerce:
            if item["link"] not in seen_products:
                seen_products.add(item["link"])
                all_products.append(item)
        
        if len(all_products) >= 10:
            break
    
    ecommerce = remove_duplicates(all_products)
    ecommerce = enrich_products(ecommerce)[:10]

    return {
        "patents": patents,
        "research": research,
        "ecommerce": ecommerce
    }