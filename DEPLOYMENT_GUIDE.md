# DEPLOYMENT GUIDE - ElitePhases Bot

## Option 1: RENDER (Recommended - 10 Minutes)

### Step 1: Prepare Your Code
1. Create `bot.py` (already done ✅)
2. Create `requirements.txt` (already done ✅)
3. Create `runtime.txt` (already done ✅)
4. Create `.gitignore` (already done ✅)
5. Create `README.md` (already done ✅)

### Step 2: Push to GitHub
```bash
git init
git add .
git commit -m "Initial ElitePhases bot deployment"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/elitephases-bot.git
git push -u origin main
```

### Step 3: Deploy to Render
1. Go to render.com
2. Click "New +"
3. Select "Web Service"
4. Connect your GitHub account
5. Select: elitephases-bot repository
6. Name: elitephases-bot
7. Runtime: Python 3
8. Build Command: pip install -r requirements.txt
9. Start Command: python elitephases_bot.py
10. Click "Create Web Service"

### Step 4: Add Environment Variable
1. In Render dashboard
2. Go to your service
3. Click "Environment"
4. Add variable:
   - Key: BOT_TOKEN
   - Value: 8065271169:AAGd89dBBcEYrYdt04Y0uXDfVtR_2C-Uec4
5. Save

### Step 5: Monitor Deployment
1. Watch the build log
2. When it says "Service is live"
3. Your bot is running! ✅

---

## Option 2: HEROKU (Alternative - 15 Minutes)

### Step 1: Install Heroku CLI
```bash
brew install heroku  # Mac
# Or download from heroku.com
```

### Step 2: Login
```bash
heroku login
```

### Step 3: Create App
```bash
heroku create elitephases-bot
```

### Step 4: Add Bot Token
```bash
heroku config:set BOT_TOKEN=8065271169:AAGd89dBBcEYrYdt04Y0uXDfVtR_2C-Uec4
```

### Step 5: Deploy
```bash
git init
git add .
git commit -m "ElitePhases bot"
git push heroku main
```

### Step 6: Scale Worker
```bash
heroku ps:scale worker=1
```

### Step 7: View Logs
```bash
heroku logs --tail
```

---

## Testing Your Bot

1. Open Telegram
2. Search: @elitephasebot
3. Send: /start
4. Should see menu with buttons ✅
5. Try: /plans, /pricing, /rules, /support
6. Try typing: "hello", "what are the plans", "contact me"

---

## Troubleshooting

### Bot not responding
- Check bot token is correct
- Check logs in Render/Heroku dashboard
- Ensure Python version is 3.10.6

### Module not found
```bash
pip install -r requirements.txt
```

### Bot keeps crashing
- Check for syntax errors
- Review logs for error messages
- Ensure all dependencies are installed

---

## Bot Commands

/start - Main menu
/plans - View plans
/pricing - Pricing
/rules - Rules & terms
/faq - FAQ
/support - Support
/contact - Request callback
/agree - Accept terms
/help - Help menu
/busy - Busy response

---

## Make Changes

To update bot messages:

1. Edit `elitephases_bot.py`
2. Update `PREDEFINED_REPLIES` dictionary
3. Commit: `git add . && git commit -m "Updated replies"`
4. Push: `git push origin main`
5. Render/Heroku auto-deploys (watch logs)

---

## Next Steps

1. ✅ Deploy bot to Render/Heroku
2. Test all commands
3. Add more predefined replies as needed
4. Connect to database (optional)
5. Add payment processing (optional)
6. Monitor bot usage

---

## Support

Questions? Check:
- README.md
- elitephases_bot.py (code comments)
- Telegram Bot API: https://core.telegram.org/bots/api
