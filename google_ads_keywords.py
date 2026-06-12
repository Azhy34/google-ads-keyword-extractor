import os
import sys
from dotenv import load_dotenv
from google.ads.googleads.client import GoogleAdsClient
from google.ads.googleads.errors import GoogleAdsException

# Load environment variables from .env file
load_dotenv()

# List of location codes (e.g., 2276 for Germany, 2840 for United States)
# See Google Ads API docs for targeting constants: 
# https://developers.google.com/google-ads/api/reference/data/geotargets
DEFAULT_LOCATION_ID = "2276"  # Germany
DEFAULT_LANGUAGE_ID = "1001"  # German (1000 is English)

def get_ads_client():
    """Initializes GoogleAdsClient using environment variables."""
    # Build configuration dict matching the structure Google Ads client library expects
    config = {
        "developer_token": os.getenv("GOOGLE_ADS_DEVELOPER_TOKEN"),
        "client_id": os.getenv("GOOGLE_ADS_CLIENT_ID"),
        "client_secret": os.getenv("GOOGLE_ADS_CLIENT_SECRET"),
        "refresh_token": os.getenv("GOOGLE_ADS_REFRESH_TOKEN"),
        "use_proto_plus": True
    }
    
    # Check for required variables
    missing = [k for k, v in config.items() if not v]
    if missing:
        print(f"Error: Missing environment variables: {', '.join(missing)}")
        print("Please check your .env file.")
        sys.exit(1)
        
    login_customer_id = os.getenv("GOOGLE_ADS_LOGIN_CUSTOMER_ID")
    if login_customer_id:
        config["login_customer_id"] = login_customer_id
        
    return GoogleAdsClient.load_from_dict(config)

def generate_keyword_ideas(client, customer_id, location_ids, language_id, keywords):
    """Fetches keyword ideas and historical metrics from Google Ads API."""
    keyword_plan_idea_service = client.get_service("KeywordPlanIdeaService")
    
    # Configure the location & language constants
    geo_target_constants = [
        client.get_service("GeoTargetConstantService").geo_target_constant_path(loc_id)
        for loc_id in location_ids
    ]
    language = client.get_service("LanguageConstantService").language_constant_path(language_id)
    
    # Define request details
    request = client.get_type("GenerateKeywordIdeasRequest")
    request.customer_id = customer_id
    request.language = language
    request.geo_target_constants.extend(geo_target_constants)
    request.include_adult_keywords = False
    request.keyword_plan_network = client.enums.KeywordPlanNetworkEnum.GOOGLE_SEARCH
    
    # Set the keyword seeds
    request.keyword_seed.keywords.extend(keywords)
    
    print(f"Fetching keyword ideas for: {', '.join(keywords)}...")
    
    try:
        # Call the API
        keyword_ideas = keyword_plan_idea_service.generate_keyword_ideas(request=request)
        
        # Output results
        print("\n" + "=" * 80)
        print(f"{'Keyword':<40} | {'Avg. Monthly Searches':<20} | {'Competition':<15}")
        print("=" * 80)
        
        for idea in keyword_ideas:
            metrics = idea.keyword_idea_metrics
            avg_searches = metrics.avg_monthly_searches if metrics else 0
            competition = metrics.competition.name if metrics else "UNKNOWN"
            print(f"{idea.text:<40} | {avg_searches:<20} | {competition:<15}")
            
        print("=" * 80 + "\n")
        
    except GoogleAdsException as ex:
        print(f"Request with ID '{ex.request_id}' failed with status '{ex.error.code().name}' and includes the following errors:")
        for error in ex.failure.errors:
            print(f"\tError code: {error.error_code}")
            print(f"\tMessage: {error.message}")
            if error.location:
                for field_path_element in error.location.field_path_elements:
                    print(f"\t\tOn field: {field_path_element.field_name}")
        sys.exit(1)

def main():
    # Retrieve customer ID from environment
    customer_id = os.getenv("GOOGLE_ADS_LOGIN_CUSTOMER_ID")
    if not customer_id:
        print("Error: GOOGLE_ADS_LOGIN_CUSTOMER_ID is not set in your .env file.")
        sys.exit(1)
        
    # Standardize customer ID (remove hyphens if present)
    customer_id = customer_id.replace("-", "").strip()
    
    # Define seeds (modify these to search different terms)
    seeds = ["kundenakquise", "leadgenerierung", "ki automatisierung"]
    
    client = get_ads_client()
    generate_keyword_ideas(
        client=client,
        customer_id=customer_id,
        location_ids=[DEFAULT_LOCATION_ID],
        language_id=DEFAULT_LANGUAGE_ID,
        keywords=seeds
    )

if __name__ == "__main__":
    main()
