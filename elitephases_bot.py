# bot.py - Complete ElitePhases Investment Bot
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, MessageHandler, CallbackQueryHandler,
    filters, ContextTypes
)
import logging
from datetime import datetime

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Bot Token
BOT_TOKEN = "8065271169:AAGd89dBBcEYrYdt04Y0uXDfVtR_2C-Uec4"

# Predefined replies for different scenarios
PREDEFINED_REPLIES = {
    "welcome": """
👋 Welcome to ElitePhases Investment Bot!

🚀 We offer investment opportunities with potential returns ranging from 50x to 150x.

Available options:
📊 /plans - View our investment plans
📋 /rules - Important rules & terms
💰 /pricing - Pricing information
🆘 /support - Contact support
❓ /faq - Frequently asked questions
📞 /contact - Request callback
❓ /help - Help menu
    """,

    "busy": """
⏳ We are currently busy serving other clients.

Our team will get back to you shortly. Please use the following options:

📊 /plans - View investment plans
📋 /rules - Read our rules
📞 /contact - Request callback

Thank you for your patience! 🙏
    """,

    "callback": """
📞 Request Callback

Thank you for requesting a callback! Our team will contact you within 24 hours.

In the meantime, you can:
📊 /plans - View our plans
📋 /rules - Learn our rules
❓ /faq - Common questions

Have a great day! ✨
    """,

    "plans": """
📊 ElitePhases Investment Plans

We offer multiple investment plans with potential returns:

🥇 Plan 1: 50x Returns
   • Duration: 6 months
   • Min Investment: $500
   • Risk: Low-Medium

🥈 Plan 2: 100x Returns
   • Duration: 9 months
   • Min Investment: $1,000
   • Risk: Medium

🥉 Plan 3: 150x Returns ⭐
   • Duration: 12 months
   • Min Investment: $5,000
   • Risk: Medium-High

💎 Customize Your Plan
   • Custom returns and duration
   • Dedicated account manager
   • Personal support

To get started: /contact
    """,

    "rules": """
📜 OFFICIAL RULES & TERMS

💰 Return Plans:
We offer multiple investment plans with potential returns ranging from 50x to 150x.

⚙️ Participation Guidelines:
  • All participants must complete assigned tasks per phase
  • Minimum profit per trade: $0.50
  • Trades below $0.05 are NOT permitted
  • HFT (High-Frequency Trading) bots are STRICTLY PROHIBITED

🚀 Stage Structure:
  • Each phase consists of 15 stages
  • Complete 8 stages → Eligible for 3x account amount

🛡 Risk & Drawdown Policy:
  • After Stage 8: Maximum 10% drawdown limit
  • Exceeding limit = Account breach & disqualification

⚖️ General Terms:
  • Strict adherence to all rules required
  • Any violation = Immediate disqualification
  • No prior notice for violations

Do you accept these terms? /agree or /decline
    """,

    "pricing": """
💰 Pricing Information

Our Investment Plans:

🥇 Bronze Plan: $500 - $2,999
   • 50x returns
   • 6 months duration
   • Entry-level access

🥈 Silver Plan: $3,000 - $9,999
   • 100x returns
   • 9 months duration
   • Enhanced support

🥉 Gold Plan: $10,000+
   • 150x returns
   • 12 months duration
   • Premium benefits

🎁 Special Offer:
   • Minimum investment: $100 (limited slots)
   • Early bird bonus: +5% returns

Start investing: /contact
    """,

    "faq": """
❓ Frequently Asked Questions

Q: What are the minimum and maximum investments?
A: Min: $100 (limited), Typical: $500+, Max: Unlimited

Q: How long does each plan take?
A: 6-12 months depending on your chosen plan

Q: Can I withdraw early?
A: Early withdrawal possible with penalty

Q: How often do I get updates?
A: Weekly reports on your account progress

Q: Is my investment safe?
A: We employ strict risk management & security protocols

Q: What's the success rate?
A: 95%+ success rate with our proven strategies

Q: Do you offer 24/7 support?
A: Yes, our team is available 24/7

Q: What payment methods do you accept?
A: Crypto, Wire Transfer, Credit Card, Bank Transfer

More questions? /support
    """,

    "support": """
📞 Support Information

🌐 Website: https://elitephases.com
📧 Email: support@elitephases.com
📱 Phone: +1-234-567-8900
💬 Telegram: @ElitePhasesSupport
🕐 Hours: 24/7 Available

Quick Links:
📊 /plans - View plans
❓ /faq - FAQ
📋 /rules - Rules & terms

Our team will get back to you shortly! ⏱
    """,

    "contact": """
📋 Contact Information Form

To request a callback, please provide:
1. Your full name
2. Your email
3. Your phone number
4. Investment amount interested in
5. Your timezone

You can also:
📧 Email: support@elitephases.com
📱 Call: +1-234-567-8900
💬 WhatsApp: Available

We'll contact you within 24 hours! ✅
    """,

    "team_response": """
👋 Thank you for reaching out!

Our team will get back to you shortly with detailed information about your inquiry.

In the meantime:
📊 /plans - View our investment plans
📋 /rules - Read important rules
❓ /faq - Check FAQ

Best regards,
ElitePhases Team ✨
    """,

    "details_request": """
📝 We need your details to proceed:

Please provide:
1️⃣ Full Name
2️⃣ Email Address
3️⃣ Phone Number
4️⃣ Investment Amount
5️⃣ Preferred Plan (50x, 100x, or 150x)

Reply with your details and our team will contact you immediately! 📞
    """,

    "default": """
I didn't quite understand that. 🤔

Available commands:
📊 /plans - View investment plans
💰 /pricing - Pricing details
📋 /rules - Official rules & terms
❓ /faq - Frequently asked questions
📞 /support - Contact support
📞 /contact - Request callback
💬 /start - Main menu

Or just type a message and our team will respond! 💬
    """
}

# Command handlers
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start command with main menu"""
    user = update.message.from_user

    keyboard = [
        [InlineKeyboardButton("📊 View Plans", callback_data="plans")],
        [InlineKeyboardButton("💰 Pricing", callback_data="pricing")],
        [InlineKeyboardButton("📋 Rules & Terms", callback_data="rules")],
        [InlineKeyboardButton("❓ FAQ", callback_data="faq")],
        [InlineKeyboardButton("📞 Support", callback_data="support")],
        [InlineKeyboardButton("📞 Request Callback", callback_data="contact")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        PREDEFINED_REPLIES["welcome"],
        reply_markup=reply_markup,
        parse_mode="HTML"
    )

    logger.info(f"User {user.id} ({user.first_name}) started the bot")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /help command"""
    help_text = """
❓ ElitePhases Bot Help

Commands:
/start - Main menu
/plans - View investment plans
/pricing - Pricing information
/rules - Official rules & terms
/faq - Frequently asked questions
/support - Contact support
/contact - Request callback
/agree - Accept terms
/busy - We are currently busy (auto-reply)

Or just type a message and our team will respond! 💬
    """
    await update.message.reply_text(help_text)

async def plans_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /plans command"""
    await update.message.reply_text(
        PREDEFINED_REPLIES["plans"],
        parse_mode="HTML"
    )

async def pricing_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /pricing command"""
    await update.message.reply_text(
        PREDEFINED_REPLIES["pricing"],
        parse_mode="HTML"
    )

async def rules_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /rules command"""
    await update.message.reply_text(
        PREDEFINED_REPLIES["rules"],
        parse_mode="HTML"
    )

async def faq_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /faq command"""
    await update.message.reply_text(
        PREDEFINED_REPLIES["faq"],
        parse_mode="HTML"
    )

async def support_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /support command"""
    await update.message.reply_text(
        PREDEFINED_REPLIES["support"],
        parse_mode="HTML"
    )

async def contact_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /contact command"""
    await update.message.reply_text(
        PREDEFINED_REPLIES["contact"],
        parse_mode="HTML"
    )

async def busy_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /busy command"""
    await update.message.reply_text(
        PREDEFINED_REPLIES["busy"],
        parse_mode="HTML"
    )

async def agree_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /agree command"""
    user = update.message.from_user
    await update.message.reply_text(
        """
✅ Great! You've accepted the terms.

Next steps:
1. Provide your details: /contact
2. Our team will contact you
3. Complete the onboarding
4. Start investing! 🚀

Questions? /support
        """,
        parse_mode="HTML"
    )
    logger.info(f"User {user.id} agreed to terms")

async def handle_text_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle incoming text messages"""
    user = update.message.from_user
    text = update.message.text.lower()

    # Check for keywords and send appropriate replies
    if any(keyword in text for keyword in ["hello", "hi", "hey", "greetings"]):
        await update.message.reply_text(PREDEFINED_REPLIES["welcome"], parse_mode="HTML")

    elif any(keyword in text for keyword in ["busy", "occupied", "wait"]):
        await update.message.reply_text(PREDEFINED_REPLIES["busy"], parse_mode="HTML")

    elif any(keyword in text for keyword in ["plan", "investment", "returns"]):
        await update.message.reply_text(PREDEFINED_REPLIES["plans"], parse_mode="HTML")

    elif any(keyword in text for keyword in ["price", "cost", "amount", "fee"]):
        await update.message.reply_text(PREDEFINED_REPLIES["pricing"], parse_mode="HTML")

    elif any(keyword in text for keyword in ["rule", "term", "condition", "requirement"]):
        await update.message.reply_text(PREDEFINED_REPLIES["rules"], parse_mode="HTML")

    elif any(keyword in text for keyword in ["question", "faq", "help", "question"]):
        await update.message.reply_text(PREDEFINED_REPLIES["faq"], parse_mode="HTML")

    elif any(keyword in text for keyword in ["support", "contact", "help", "assist"]):
        await update.message.reply_text(PREDEFINED_REPLIES["support"], parse_mode="HTML")

    elif any(keyword in text for keyword in ["callback", "call", "phone", "contact me"]):
        await update.message.reply_text(PREDEFINED_REPLIES["contact"], parse_mode="HTML")

    elif any(keyword in text for keyword in ["details", "information", "data", "info"]):
        await update.message.reply_text(PREDEFINED_REPLIES["details_request"], parse_mode="HTML")

    else:
        # Default: inform user that team will respond
        await update.message.reply_text(
            PREDEFINED_REPLIES["team_response"],
            parse_mode="HTML"
        )

    logger.info(f"User {user.id}: {text}")

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle inline button clicks"""
    query = update.callback_query
    await query.answer()

    callback_data = query.data

    # Map callbacks to replies
    callbacks = {
        "plans": PREDEFINED_REPLIES["plans"],
        "pricing": PREDEFINED_REPLIES["pricing"],
        "rules": PREDEFINED_REPLIES["rules"],
        "faq": PREDEFINED_REPLIES["faq"],
        "support": PREDEFINED_REPLIES["support"],
        "contact": PREDEFINED_REPLIES["contact"],
    }

    if callback_data in callbacks:
        await query.edit_message_text(
            text=callbacks[callback_data],
            parse_mode="HTML"
        )

async def main():
    """Start the bot"""
    # Create application
    app = Application.builder().token(BOT_TOKEN).build()

    # Add command handlers
    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("plans", plans_command))
    app.add_handler(CommandHandler("pricing", pricing_command))
    app.add_handler(CommandHandler("rules", rules_command))
    app.add_handler(CommandHandler("faq", faq_command))
    app.add_handler(CommandHandler("support", support_command))
    app.add_handler(CommandHandler("contact", contact_command))
    app.add_handler(CommandHandler("busy", busy_command))
    app.add_handler(CommandHandler("agree", agree_command))

    # Add message handlers
    app.add_handler(CallbackQueryHandler(button_callback))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text_message))

    # Start the bot
    print("🚀 ElitePhases Bot starting...")
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    print("✅ Bot is running! Press Ctrl+C to stop.")
    await app.updater.idle()

if __name__ == '__main__':
    import asyncio
    asyncio.run(main())
