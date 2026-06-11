# 🎟️ Coupon Bot - Automated Coupon Scanner & Validator

An intelligent web scraping bot that automatically scans popular coupon websites, validates offers in real-time, and feeds you the best deals.

## 🌐 Supported Websites

- RetailMeNot
- Slickdeals
- DealNews
- Brad's Deals
- Dealspotr
- Groupon
- Woot
- Coupon.com

## 🎯 Features

✅ **Automated Web Scraping** - Scan multiple coupon websites simultaneously  
✅ **Dynamic Content Loading** - Auto-scroll to load lazy-loaded coupons  
✅ **Real-time Validation** - Verify coupon validity and discount rates  
✅ **Deal Feed** - Aggregated feed of the latest coupons  
✅ **Filtering** - Filter by category, discount percentage, expiry date  
✅ **Notifications** - Get alerts for high-value deals  
✅ **Database Storage** - Store coupons for historical analysis  

## 🏗️ Project Structure

```
Rrs/
├── config/
│   ├── websites.json          # Target website configurations
│   ├── settings.py            # Bot settings
│   └── logging_config.py      # Logging setup
├── scrapers/
│   ├── __init__.py
│   ├── base_scraper.py        # Base scraper class
│   ├── retailmenot.py         # RetailMeNot scraper
│   ├── slickdeals.py          # Slickdeals scraper
│   ├── dealnews.py            # DealNews scraper
│   └── scraper_factory.py     # Factory pattern for scrapers
├── validators/
│   ├── __init__.py
│   ├── coupon_validator.py    # Validate coupons
│   ├── regex_patterns.py      # Coupon code patterns
│   └── date_validator.py      # Check expiry dates
├── database/
│   ├── __init__.py
│   ├── models.py              # SQLAlchemy models
│   ├── database.py            # DB connection & operations
│   └── migrations.py          # Database schema migrations
├── feed/
│   ├── __init__.py
│   ├── feed_manager.py        # Manage coupon feed
│   ├── filters.py             # Filter coupons
│   └── sorters.py             # Sort by relevance
├── notifications/
│   ├── __init__.py
│   ├── notifier.py            # Send notifications
│   ├── email_sender.py        # Email notifications
│   └── webhook_sender.py      # Webhook notifications
├── api/
│   ├── __init__.py
│   ├── app.py                 # Flask/FastAPI app
│   ├── routes.py              # API endpoints
│   └── middleware.py          # Auth & logging middleware
├── utils/
│   ├── __init__.py
│   ├── http_client.py         # HTTP request wrapper
│   ├── browser_driver.py      # Selenium/Puppeteer wrapper
│   ├── date_utils.py          # Date parsing utilities
│   └── logger.py              # Custom logger
├── tests/
│   ├── __init__.py
│   ├── test_scrapers.py       # Test scrapers
│   ├── test_validators.py     # Test validators
│   └── test_api.py            # Test API endpoints
├── requirements.txt           # Python dependencies
├── .env.example               # Environment variables template
├── docker-compose.yml         # Docker setup
├── main.py                    # Entry point
└── scheduler.py               # Scheduled jobs
```

## 🚀 Getting Started

1. **Clone & Setup**
   ```bash
   git clone https://github.com/raviranjan939/Rrs.git
   cd Rrs
   pip install -r requirements.txt
   ```

2. **Configure**
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

3. **Run Bot**
   ```bash
   python main.py
   ```

4. **Access API**
   ```
   http://localhost:5000/api/coupons
   ```

## 📊 Database Schema

- **Coupons**: Store coupon details (code, discount, validity)
- **Sources**: Track scraped websites
- **Validations**: Log coupon validation results
- **Users**: Track user preferences & interests
- **Notifications**: Store notification history

## 🔧 Technology Stack

- **Python 3.9+** - Core language
- **Selenium/Puppeteer** - Browser automation
- **BeautifulSoup4** - HTML parsing
- **SQLAlchemy** - ORM
- **PostgreSQL/SQLite** - Database
- **Flask/FastAPI** - REST API
- **APScheduler** - Job scheduling
- **Redis** - Caching & queue

## 📝 License

MIT License

## 👤 Author

[raviranjan939](https://github.com/raviranjan939)
