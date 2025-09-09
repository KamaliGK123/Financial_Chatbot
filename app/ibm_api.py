# PFC/app/ibm_api.py
import os
from ibm_watson_natural_language_understanding_v1 import NaturalLanguageUnderstandingV1
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator
from ibm_watson_natural_language_understanding_v1.features import Features, KeywordsOptions, EntitiesOptions, SentimentOptions

class IBMWatsonxNLU:
    def __init__(self):
        # Retrieve API key and service URL from environment variables or replace directly
        api_key = os.getenv("IBM_API_KEY", "YOUR_IBM_API_KEY")
        service_url = os.getenv("IBM_SERVICE_URL", "YOUR_IBM_SERVICE_URL")

        if api_key == "YOUR_IBM_API_KEY" or service_url == "YOUR_IBM_SERVICE_URL":
            print("WARNING: IBM_API_KEY or IBM_SERVICE_URL environment variables not set. Using placeholders.")

        authenticator = IAMAuthenticator(api_key)
        self.nlu = NaturalLanguageUnderstandingV1(
            version='2022-04-07', # Use a recent API version
            authenticator=authenticator
        )
        self.nlu.set_service_url(service_url)

    def analyze_text(self, text: str):
        """
        Analyzes the given text for keywords, entities, and sentiment using IBM Watsonx NLU.
        """
        try:
            response = self.nlu.analyze(
                text=text,
                features=Features(
                    keywords=KeywordsOptions(
                        sentiment=True,
                        emotion=True,
                        limit=5
                    ),
                    entities=EntitiesOptions(
                        sentiment=True,
                        emotion=True,
                        limit=5
                    ),
                    sentiment=SentimentOptions(),
                )
            ).get_result()
            return response
        except Exception as e:
            print(f"Error analyzing text with IBM Watsonx NLU: {e}")
            return {"error": str(e)}

if __name__ == "__main__":
    # Example usage (replace with your actual text)
    nlu_service = IBMWatsonxNLU()
    sample_text = "IBM Watsonx is a powerful platform for AI development. I am very happy with its capabilities."
    analysis_results = nlu_service.analyze_text(sample_text)
    import json
    print(json.dumps(analysis_results, indent=2))