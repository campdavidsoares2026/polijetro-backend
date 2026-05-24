import os
import requests
from dotenv import load_dotenv
from supabase import create_client, Client

load_dotenv()

META_ACCESS_TOKEN = os.getenv("META_ACCESS_TOKEN")
META_ACCOUNT_ID = os.getenv("META_ACCOUNT_ID")
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def get_meta_metrics():
    """Fetch campaign metrics from Meta Ads API"""
    url = f"https://graph.instagram.com/v18.0/act_{META_ACCOUNT_ID}/insights"
    params = {
        "fields": "campaign_id,campaign_name,spend,actions",
        "access_token": META_ACCESS_TOKEN
    }
    response = requests.get(url, params=params)
    return response.json()

def calculate_cpee(spend, leads):
    """Calculate Cost Per Electoral Engagement"""
    if leads == 0:
        return 0
    return spend / leads

def send_to_slack(message):
    """Send report to Slack"""
    payload = {"text": message}
    requests.post(SLACK_WEBHOOK_URL, json=payload)

def main():
    """Main function to run daily report"""
    try:
        metrics = get_meta_metrics()
        # Process and save metrics
        send_to_slack(f"Daily report completed: {len(metrics.get('data', []))} campaigns processed")
    except Exception as e:
        send_to_slack(f"Error in daily report: {str(e)}")

if __name__ == "__main__":
    main()