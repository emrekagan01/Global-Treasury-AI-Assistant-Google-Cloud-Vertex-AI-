from google.cloud import discoveryengine_v1beta as discoveryengine

def ask_treasury_assistant(project_id, location, data_store_id, user_query):
    """Vertex AI Search API entegrasyonu."""
    client = discoveryengine.SearchServiceClient()
    
    serving_config = f"projects/{project_id}/locations/{location}/collections/default_collection/dataStores/{data_store_id}/servingConfigs/default_search"

    request = discoveryengine.SearchRequest(
        serving_config=serving_config,
        query=user_query,
        page_size=1,
    )

    response = client.search(request)

    print(f"--- Query: {user_query} ---")
    for result in response.results:
        # Grounded cevabı yazdırır
        answer = result.document.derived_struct_data.get('extractive_answers')[0].get('content')
        print(f"AI Response: {answer}")

# Kullanım örneği:
# ask_treasury_assistant("PROJECT_ID", "global", "DATA_STORE_ID", "Investment policy for crypto?")