from notion_client import Client
from config import NOTION_TOKEN, NOTION_PAGE_ID

notion = Client(auth=NOTION_TOKEN)

def update_notion(content):
    # Simplified version for testing - just prints the content
    print(f"Would update Notion with: {content}")
    return True
