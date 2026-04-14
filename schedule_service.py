#!/usr/bin/env python3
"""
Schedule service for sending messages and resetting usage quota.
- Sends "hi" message on weekdays (Mon-Fri) at 7:00 AM and 12:00 PM Taiwan time
- Resets usage quota every 5 hours
"""

import os
import sys
from datetime import datetime
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from apscheduler.triggers.interval import IntervalTrigger
import pytz
from anthropic import Anthropic

# Initialize Anthropic client
client = Anthropic()

# Taiwan timezone
TAIWAN_TZ = pytz.timezone('Asia/Taipei')

# Global usage tracking
usage_state = {
    'message_count': 0,
    'last_reset': datetime.now(TAIWAN_TZ),
    'api_calls': 0
}


def send_message():
    """Send 'hi' message using Claude Haiku model."""
    try:
        print(f"[{datetime.now(TAIWAN_TZ)}] Sending message...")

        message = client.messages.create(
            model="claude-3-5-haiku-20241022",
            max_tokens=100,
            messages=[
                {
                    "role": "user",
                    "content": "Say 'hi' in a friendly way, just one short sentence."
                }
            ]
        )

        response_text = message.content[0].text
        usage_state['message_count'] += 1
        usage_state['api_calls'] += 1

        print(f"[{datetime.now(TAIWAN_TZ)}] ✓ Message sent successfully!")
        print(f"Response: {response_text}")
        print(f"Usage - Messages: {usage_state['message_count']}, API Calls: {usage_state['api_calls']}")

        return True
    except Exception as e:
        print(f"[{datetime.now(TAIWAN_TZ)}] ✗ Error sending message: {e}", file=sys.stderr)
        return False


def reset_usage():
    """Reset usage quota."""
    try:
        old_count = usage_state['message_count']
        usage_state['message_count'] = 0
        usage_state['api_calls'] = 0
        usage_state['last_reset'] = datetime.now(TAIWAN_TZ)

        print(f"[{datetime.now(TAIWAN_TZ)}] 🔄 Usage quota reset!")
        print(f"Previous message count: {old_count}")
        print(f"Reset time: {usage_state['last_reset']}")

        return True
    except Exception as e:
        print(f"[{datetime.now(TAIWAN_TZ)}] ✗ Error resetting usage: {e}", file=sys.stderr)
        return False


def get_status():
    """Get current status."""
    uptime = datetime.now(TAIWAN_TZ) - usage_state['last_reset']
    print(f"\n{'='*50}")
    print(f"Schedule Service Status")
    print(f"{'='*50}")
    print(f"Current time (Taiwan): {datetime.now(TAIWAN_TZ).strftime('%Y-%m-%d %H:%M:%S %Z')}")
    print(f"Messages sent since reset: {usage_state['message_count']}")
    print(f"Total API calls: {usage_state['api_calls']}")
    print(f"Last reset: {usage_state['last_reset'].strftime('%Y-%m-%d %H:%M:%S %Z')}")
    print(f"Time since reset: {uptime}")
    print(f"{'='*50}\n")


def start_scheduler():
    """Start the APScheduler background scheduler."""
    scheduler = BackgroundScheduler(timezone=TAIWAN_TZ)

    # Schedule message sending at 7:00 AM (weekdays only)
    scheduler.add_job(
        send_message,
        CronTrigger(
            hour=7,
            minute=0,
            day_of_week='0-4',  # Monday to Friday (0=Monday, 4=Friday)
            timezone=TAIWAN_TZ
        ),
        id='morning_message',
        name='Send morning message at 7:00 AM Taiwan time'
    )

    # Schedule message sending at 12:00 PM (weekdays only)
    scheduler.add_job(
        send_message,
        CronTrigger(
            hour=12,
            minute=0,
            day_of_week='0-4',  # Monday to Friday
            timezone=TAIWAN_TZ
        ),
        id='noon_message',
        name='Send noon message at 12:00 PM Taiwan time'
    )

    # Schedule usage reset every 5 hours
    scheduler.add_job(
        reset_usage,
        IntervalTrigger(hours=5),
        id='reset_usage',
        name='Reset usage quota every 5 hours'
    )

    # Schedule status check every hour
    scheduler.add_job(
        get_status,
        IntervalTrigger(hours=1),
        id='status_check',
        name='Print status every hour'
    )

    scheduler.start()
    print("\n" + "="*50)
    print("Schedule Service Started")
    print("="*50)
    print("Scheduled tasks:")
    print("  • 7:00 AM (weekdays) - Send 'hi' message")
    print("  • 12:00 PM (weekdays) - Send 'hi' message")
    print("  • Every 5 hours - Reset usage quota")
    print("  • Every 1 hour - Print status")
    print(f"Timezone: Asia/Taipei")
    print(f"Start time: {datetime.now(TAIWAN_TZ).strftime('%Y-%m-%d %H:%M:%S %Z')}")
    print("="*50 + "\n")

    return scheduler


if __name__ == "__main__":
    # Check for API key
    if not os.getenv('ANTHROPIC_API_KEY'):
        print("Error: ANTHROPIC_API_KEY environment variable not set")
        sys.exit(1)

    try:
        # Start scheduler
        scheduler = start_scheduler()

        # Keep the program running
        print("Press Ctrl+C to stop the scheduler...")
        import time
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down scheduler...")
        scheduler.shutdown()
        print("Scheduler stopped.")
        sys.exit(0)
    except Exception as e:
        print(f"Fatal error: {e}", file=sys.stderr)
        sys.exit(1)
