# Schedule Service - Message & Usage Reset

This service automatically sends messages and resets usage quota on a scheduled basis using Claude Haiku model.

## Features

- **Message Scheduling**: Sends "hi" message every weekday (Monday-Friday) at:
  - 7:00 AM Taiwan time
  - 12:00 PM Taiwan time

- **Usage Reset**: Automatically resets usage quota every 5 hours

- **Status Monitoring**: Prints service status every hour

## Requirements

- Python 3.8+
- Anthropic API key

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up your Anthropic API key:
```bash
export ANTHROPIC_API_KEY="your-api-key-here"
```

## Usage

Start the service:
```bash
python schedule_service.py
```

The service will run in the background and execute scheduled tasks:
- 7:00 AM weekdays: Send message
- 12:00 PM weekdays: Send message
- Every 5 hours: Reset usage quota
- Every 1 hour: Print status

## Configuration

All times are in **Asia/Taipei (Taiwan) timezone**.

### Schedule Details

| Task | Schedule | Timezone |
|------|----------|----------|
| Morning Message | 7:00 AM Mon-Fri | Taiwan |
| Noon Message | 12:00 PM Mon-Fri | Taiwan |
| Usage Reset | Every 5 hours | N/A |
| Status Report | Every 1 hour | Taiwan |

## Model Used

- **Model**: Claude 3.5 Haiku (`claude-3-5-haiku-20241022`)
- **Max Tokens**: 100 per message

## Monitoring

The service provides real-time status updates including:
- Message count since last reset
- Total API calls made
- Last reset timestamp
- Time elapsed since reset

## Stopping the Service

Press `Ctrl+C` to gracefully shut down the scheduler.

## Troubleshooting

1. **API Key not found**: Make sure `ANTHROPIC_API_KEY` environment variable is set
2. **No messages being sent**: Verify the current time and that it's a weekday
3. **Port conflicts**: The service runs in the background, no port binding required
