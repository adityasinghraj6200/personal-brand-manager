from apscheduler.schedulers.background import BackgroundScheduler
from utils.linkedin_scraper import get_linkedin_profile_data
from utils.x_scraper import get_x_profile_data
from utils.ai_suggester import generate_suggestions
from utils.notion_updater import update_notion

def weekly_process():
    profile_data = get_linkedin_profile_data("demo_user")
    suggestions = generate_suggestions(profile_data)
    update_notion(suggestions)

def schedule_weekly_task():
    scheduler = BackgroundScheduler()
    scheduler.add_job(weekly_process, 'cron', day_of_week='sun', hour=9)
    scheduler.start() 