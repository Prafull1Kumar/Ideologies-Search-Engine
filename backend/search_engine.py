import json
import os
import requests
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from custom_search_engine import main
# from 
import time

indexer = None
def setUpSearchEngine():
    global indexer
    indexer = main()
# ====== Custom Search (TF-IDF) ======
def search_documents(query):
    
    global indexer
    time1=time.time()
    results= indexer.search(query, use_pagerank=False,use_hits=True,use_vector_space=False)
    time2=time.time()
    print("Search Time :-",time2-time1)
    
    return results

def search_vector_relevance_documents(query):
    
    global indexer
    time1=time.time()
    results= indexer.search(query, use_pagerank=False,use_hits=False,use_vector_space=False)
    time2=time.time()
    print("Search Time :-",time2-time1)
    
    return results

def search_hit_documents(query):
    
    global indexer
    time1=time.time()
    results= indexer.search(query, use_pagerank=False,use_hits=True,use_vector_space=False)
    time2=time.time()
    print("Search Time :-",time2-time1)
    
    return results

def search_page_rank_documents(query):
    
    global indexer
    time1=time.time()
    results= indexer.search(query, use_pagerank=True,use_hits=False,use_vector_space=False)
    time2=time.time()
    print("Search Time :-",time2-time1)
    
    return results


# ====== Tavily API Search ======
def get_tavily_results(query, num_results=5):
    api_key = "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"  # Replace with your Tavily key
    endpoint = "https://api.tavily.com/search"

    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    payload = {
        "query": query,
        "search_depth": "basic",
        "include_answer": False,
        "include_raw_content": False,
        "max_results": num_results
    }

    try:
        response = requests.post(endpoint, json=payload, headers=headers)
        response.raise_for_status()
        tavily_data = response.json()

        results = []
        for item in tavily_data.get("results", []):
            results.append({
                "title": item.get("title", ""),
                "url": item.get("url", ""),
                "snippet": item.get("content", "")
            })
        return results
    except Exception as e:
        return [{"title": "Tavily Error", "url": "", "snippet": str(e)}]
