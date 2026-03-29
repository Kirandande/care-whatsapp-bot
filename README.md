# CARE WhatsApp Bot 🏥

A WhatsApp-based bot built for the CARE healthcare platform by Open Healthcare Network.
This bot allows patients and hospital staff to access healthcare information directly
through WhatsApp — no app or login required.

---

## What This Bot Does

### For Patients
- View their medical records
- Check current medications
- View procedures done
- Check upcoming schedules

### For Hospital Staff
- View assigned patients
- Access patient records instantly
- Receive notifications

---

## How It Works

1. Patient or staff sends a WhatsApp message
2. Bot receives it via Twilio webhook
3. Message is processed by the handler
4. CARE data is fetched and sent back as reply

---

## Tech Stack

- Python
- Flask
- Twilio WhatsApp API
- Django REST Framework
- CARE API Integration

---

## Project Structure
```
care-whatsapp-bot/
├── app.py          # Main Flask app and webhook
├── handlers.py     # Message handling logic
├── .env            # API credentials
└── README.md       # Project documentation
```

---

## Related Project

This project is proposed as part of **Google Summer of Code 2026**
under **Open Healthcare Network (OHC)**.

CARE is recognized as the **50th Digital Public Good** by the United Nations.