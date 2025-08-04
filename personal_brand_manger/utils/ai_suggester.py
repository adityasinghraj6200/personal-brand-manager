import openai
from config import OPENAI_API_KEY

openai.api_key = OPENAI_API_KEY

def generate_suggestions(profile_data):
    # Simplified version for testing - returns dummy suggestions
    return {
        "bio_improvement": "Consider adding more specific achievements to your bio",
        "post_ideas": [
            "Share your experience with AI tools in marketing",
            "Post about recent industry trends you've observed",
            "Highlight a successful project or campaign"
        ],
        "hashtags": ["#marketing", "#ai", "#tech", "#personalbrand"],
        "best_times": ["Tuesday 9 AM", "Thursday 2 PM", "Friday 10 AM"]
    }
