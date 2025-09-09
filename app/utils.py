# PFC/app/utils.py
def process_nlu_results(raw_nlu_response: dict) -> dict:
    """
    Processes the raw NLU response to extract relevant information.
    """
    processed_data = {
        "sentiment": {},
        "keywords": [],
        "entities": []
    }

    if "sentiment" in raw_nlu_response and "document" in raw_nlu_response["sentiment"]:
        processed_data["sentiment"] = raw_nlu_response["sentiment"]["document"]

    if "keywords" in raw_nlu_response:
        for keyword in raw_nlu_response["keywords"]:
            processed_data["keywords"].append({
                "text": keyword.get("text"),
                "relevance": keyword.get("relevance"),
                "sentiment": keyword.get("sentiment"),
                "emotion": keyword.get("emotion")
            })

    if "entities" in raw_nlu_response:
        for entity in raw_nlu_response["entities"]:
            processed_data["entities"].append({
                "text": entity.get("text"),
                "type": entity.get("type"),
                "relevance": entity.get("relevance"),
                "sentiment": entity.get("sentiment"),
                "emotion": entity.get("emotion")
            })

    return processed_data