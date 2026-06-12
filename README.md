# Free Google Ads Keyword Extractor (Python API Boilerplate)

A simple, lightweight Python boilerplate script to fetch exact monthly search volumes and competition metrics directly from the **Google Ads API**. 

Stop paying $99/month for SEO keyword planners. You can access the official search volume database directly from Google for free, even using a test developer account with zero budget.

---

## Why Use This?
- **Data-Driven Content Strategy:** Get exact historical search volumes to structure your headers (H1 to H6) for blogs, websites, and landing pages.
- **AI/SEO Compatibility:** Structured content targeting highly searched keywords helps traditional Google ranking and AI search engines (ChatGPT, Perplexity) crawl and cite your pages accurately.
- **Zero Cost:** You don’t need active ad campaigns. You can use a free Test Account and a test developer token to retrieve valid data.

---

## Quick Setup Guide

### 1. Prerequisites & Installation
Ensure you have Python 3.8+ installed. Clone this repository and install dependencies:

```bash
pip install -r requirements.txt
```

### 2. Get Your Google Ads Credentials (5-Step Walkthrough)

To fetch data, you need to authenticate with Google's API. Here is how to configure it:

#### Step A: Create a Google Ads Manager Account
1. Go to [Google Ads Manager Accounts](https://ads.google.com/home/tools/manager-accounts/) and create a manager account (choose **Manage other people's accounts**). 
2. Record your 10-digit **Customer ID** (e.g. `123-456-7890`) from the top-right corner.

#### Step B: Request a Developer Token
1. In your Ads Manager account, go to **Tools** > **Settings** > **API Center**.
2. Fill out the form to request a developer token. By default, you will be issued a **Test Access** token immediately. This is all you need! You do not need to apply for basic/standard approval.
3. Copy the token.

#### Step C: Configure Google Cloud OAuth 2.0 Credentials
1. Go to the [Google Cloud Console](https://console.cloud.google.com/).
2. Create a new project.
3. Go to **APIs & Services** > **Library** and search for **Google Ads API**. Enable it.
4. Go to **APIs & Services** > **OAuth consent screen**. Set the user type to **External**, enter your email, and add your test email as a "Test user".
5. Go to **APIs & Services** > **Credentials**. Click **+ Create Credentials** > **OAuth client ID**. Select application type **Web application** (or **Desktop App**) and click Create.
6. Copy your **Client ID** and **Client Secret**.

#### Step D: Generate Your Refresh Token
To allow your script to access the API on your behalf, you need a refresh token:
1. Google provides a standard authentication script. You can run Google's helper script from their repository to complete the OAuth consent screen approval and obtain the refresh token:
   ```bash
   # Download the authentication utility
   curl -O https://raw.githubusercontent.com/googleads/google-ads-python/main/examples/authentication/authenticate_in_web_application.py
   python authenticate_in_web_application.py --client_id YOUR_CLIENT_ID --client_secret YOUR_CLIENT_SECRET
   ```
2. Follow the terminal prompt, click the link, log in with your Google Account, and authorize access.
3. The script will output your `refresh_token` in the console.

---

## 3. Configuration

Copy the `.env.example` file to `.env`:
```bash
cp .env.example .env
```

Open `.env` and fill in the values you collected:
```ini
GOOGLE_ADS_DEVELOPER_TOKEN=your_developer_token
GOOGLE_ADS_CLIENT_ID=your_client_id.apps.googleusercontent.com
GOOGLE_ADS_CLIENT_SECRET=your_client_secret
GOOGLE_ADS_REFRESH_TOKEN=your_oauth_refresh_token
GOOGLE_ADS_LOGIN_CUSTOMER_ID=your_ads_manager_customer_id_without_dashes
```

---

## 4. Run the Script

Open `google_ads_keywords.py` and modify the `seeds` list inside the `main()` function to include your search terms. Then run:

```bash
python google_ads_keywords.py
```

### Example Output:
```text
================================================================================
Keyword                                  | Avg. Monthly Searches | Competition    
================================================================================
kundenakquise                            | 4400                 | LOW            
leadgenerierung                          | 1900                 | MEDIUM         
ki automatisierung                       | 1900                 | HIGH           
================================================================================
```

---

## Need to Audit Your Site's AI and Search Visibility?

Targeting keywords is only half the battle. If your website's technical structure prevents AI bots (GPTBot, ClaudeBot, PerplexityBot) from crawling your pages, your business remains invisible in conversational search results.

I built a free **AI Readiness Checker** that scans your website in 10 seconds for:
- Server-Side Rendering (SSR) issues (crucial for AI crawlers that skip JavaScript)
- `robots.txt` access rules
- `llms.txt` presence and optimization

👉 **Run a free 10-second audit on your website:** [azhyshchev.de/ai-checker](https://azhyshchev.de/ai-checker/?utm_source=github&utm_medium=referral&utm_campaign=keyword_extractor_repo&utm_content=readme_audit_link)

---

## ⚠️ Crucial Test Account Gotchas & Troubleshooting

Setting up a Google Ads API test account can be tricky. Keep these essential rules in mind to avoid errors:

### 1. Identify Your Test Account
- When logged into your Google Ads Test Manager Account, you will see a prominent **red notification bar/label** at the top of the page indicating: *"This is a test account. It cannot run ads."*
- If you do not see this red bar, you are in a production account.

### 2. The `DEVELOPER_TOKEN_NOT_APPROVED` Error
- By default, your new developer token is in **Test Access** level (unapproved). 
- **Rule:** A test developer token can **only** make requests against test accounts.
- If you configure `GOOGLE_ADS_LOGIN_CUSTOMER_ID` to use a production Google Ads account ID while using a test developer token, the API will fail with `DEVELOPER_TOKEN_NOT_APPROVED`. 
- Ensure that the client ID, developer token, and login customer ID all originate from and target your **Test Manager Account** or test sub-accounts.

### 3. Creating Test Client Accounts
- Inside your Test Manager Account dashboard, click the **+ (Plus)** button and select **Create new account** to create a test client account. 
- You can use either the Test Manager ID or the Test Client ID as your target customer ID, as long as it exists within the test account hierarchy.

### 4. Search Volume Ranges vs. Exact Numbers
- Google restricts exact search volume numbers to accounts with active ad campaigns.
- If your target account is a brand new test account with zero historical spend, the API will return broad ranges (e.g. `1K-10K` or `100-1K`) instead of exact integers (e.g. `4400`). This is normal Google Ads behavior.
- However, these ranges are still highly effective for comparative analysis and grouping keyword priorities. If you use a customer ID with active/historical spend, you will get exact numbers.

### 5. Refresh Token Expiration (7-Day Limit)
- If your generated `refresh_token` expires every 7 days, it is because your Google Cloud Console project is in **Testing** status.
- To prevent this, go to your **Google Cloud Console** > **APIs & Services** > **OAuth consent screen** and click **Publish App**. This moves the app to "In Production" status, preventing the 7-day token expiration for personal use.

---

## 💡 Pro-Tip: Integrating Keyword Extraction Into AI Agent Workflows

If you are building custom AI agents (e.g., Cursor, Claude Code, or custom LangChain/n8n bots) to write content for you, you can define this script as an **Agent Skill**.

Before drafting an article:
1. Have the agent run the keyword script with seed topics.
2. The agent reads the output table to select high-volume, low-competition keywords.
3. The agent structures the article's H1-H6 headers and writes the content based on this real-time data.

This completely automates the pipeline from keyword research to SEO-optimized layout generation.

---

### Work with Me
I build custom, code-first AI automations (RAG agents, backend workflows, and technical SEO/GEO setups).
- **Portfolio:** [azhyshchev.de](https://azhyshchev.de/?utm_source=github&utm_medium=referral&utm_campaign=keyword_extractor_repo&utm_content=readme_portfolio_link)
- **LinkedIn:** [Mikhail Azhyshchev](https://www.linkedin.com/in/azhyshchev/)
