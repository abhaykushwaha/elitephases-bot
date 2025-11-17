# ElitePhases Investment Bot 🚀

Telegram bot for ElitePhases investment opportunities with automated predefined replies.

## Features

✅ **Automated Predefined Replies**
- Plans & Pricing information
- Rules & Terms
- FAQ responses
- Support information
- Callback requests
- Team responses

✅ **Smart Message Recognition**
- Keyword-based automatic replies
- Interactive button menu
- Multiple command handlers
- 24/7 availability

✅ **Professional Business Logic**
- 50x, 100x, 150x return plans
- Investment rules & guidelines
- Stage-based structure
- Risk management policies

## Bot Features

### Commands
- `/start` - Main menu with buttons
- `/plans` - View investment plans
- `/pricing` - Pricing information
- `/rules` - Official rules & terms
- `/faq` - Frequently asked questions
- `/support` - Contact support
- `/contact` - Request callback
- `/agree` - Accept terms
- `/help` - Help menu

### Predefined Replies
- Welcome message
- Busy response
- Team response
- Details request
- Default fallback

### Smart Keywords
- "plans", "investment", "returns" → Plans
- "price", "cost", "amount" → Pricing
- "rule", "term", "condition" → Rules
- "question", "faq", "help" → FAQ
- "support", "contact" → Support
- "callback", "call", "phone" → Contact form
- "hello", "hi", "hey" → Welcome
- "busy", "occupied", "wait" → Busy response

## Installation

### Local Setup
```bash
git clone https://github.com/yourusername/elitephases-bot.git
cd elitephases-bot
pip install -r requirements.txt
python elitephases_bot.py
```

### Deploy to Render

1. Push code to GitHub
2. Go to render.com
3. Create new Web Service
4. Connect GitHub repository
5. Set environment variables:
   - `BOT_TOKEN`: Your Telegram bot token
6. Deploy!

### Deploy to Heroku

```bash
heroku login
heroku create elitephases-bot
git push heroku main
heroku ps:scale worker=1
```

## Configuration

Set your bot token in the code:
```python
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"
```

Or use environment variable:
```python
import os
BOT_TOKEN = os.getenv("BOT_TOKEN")
```

## Bot Token

Bot: @elitephasebot
Token: 8065271169:AAGd89dBBcEYrYdt04Y0uXDfVtR_2C-Uec4

## Investment Terms

### Return Plans
- 50x returns (6 months)
- 100x returns (9 months)
- 150x returns (12 months)

### Participation Guidelines
- Minimum profit per trade: $0.50
- Trades below $0.05 NOT permitted
- HFT bots STRICTLY PROHIBITED
- 15 stages per phase
- 3x account at 8 stages
- Max 10% drawdown after stage 8

## Support

📧 Email: support@elitephases.com
📱 Phone: +1-234-567-8900
🌐 Website: https://elitephases.com

## License

MIT License

## Author

ElitePhases Team
