from flask import Flask, request, jsonify
from flask_cors import CORS
from search_engine import search_documents,search_vector_relevance_documents,search_page_rank_documents,search_hit_documents, get_tavily_results,setUpSearchEngine
from custom_search_engine import main

import time
app = Flask(__name__)
CORS(app)


@app.route('/api/search', methods=['POST'])
def search():
    data = request.get_json()
    query = data.get('query', '')

    # custom_results = search_vector_relevance_documents(query)
    custom_results = get_tavily_results(query)
    google_results=search_page_rank_documents(query)
    bing_results = search_hit_documents(query)
    # google_results = get_tavily_results(query)  # Tavily mimicking Google
    # bing_results = get_tavily_results(query)    # Tavily mimicking Bing

    return jsonify({
        "custom": custom_results,
        "google": google_results,
        "bing": bing_results
    })

if __name__ == '__main__':
    print("#####################################################################")
    time1=time.time()
    setUpSearchEngine()
    time2=time.time()
    print("Initialize Time :-",time2-time1)
    app.run(debug=True)
