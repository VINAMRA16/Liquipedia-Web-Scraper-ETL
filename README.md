# 🎮 Esports Data Engineering Pipeline: BGMI Pro Series 2026

![Power BI Dashboard Placeholder](WINNER%20BMPS.png) 
*(Add a screenshot of your dark-mode dashboard to your repo and name it screenshot.png!)*

### 🚀 The Project
An end-to-end Data Engineering and Analytics pipeline that extracts live, highly secured Esports match data from Liquipedia, transforms it into a time-series matrix, and visualizes cumulative team momentum using Power BI.

### 🛠️ The Tech Stack
* **Extraction:** Python, `cloudscraper` (WAF Bypass), `BeautifulSoup4` (DOM Parsing)
* **Transformation:** Pandas, Power Query (Unpivoting, Text Cleansing, Delimiter Splitting)
* **Visualization:** Power BI, DAX (Custom logic for 10-point scoring systems)

### ⚠️ The Challenge & The Solution
Liquipedia's live match data is heavily protected by a **Cloudflare Firewall** and rendered dynamically inside a custom CSS flexbox grid (`panel-table__cell`), rendering standard Pandas `read_html()` completely blind. 

To bypass this, I engineered a custom Python scraper:
1. **The Ghost Protocol:** Deployed `cloudscraper` to mimic a legitimate browser fingerprint and solve Cloudflare's hidden JavaScript puzzles.
2. **The Timeline Slicer:** Programmatically chopped the raw HTML payload to isolate the 16-team Grand Finals from the 57-team League Stage.
3. **The Matrix Decoder:** Sliced into the custom `data-js-battle-royale` grid to extract raw text nodes, parsing Kills and Placements cleanly.

### 🔄 Data Transformation (Power Query)
The raw extraction resulted in a "Wide" matrix (16 Teams x 18 Matches). To prepare this for a time-series Line Chart, the data was ingested into Power Query where I:
* Unpivoted 18 Match columns into 288 rows of pure chronological data.
* Used custom Delimiter Splitting to separate string values (`Place: 9th | Kills: 2`).
* Scrubbed alphabetical characters to cast the columns as pure integers.

### 📈 Analytics Engine (DAX)
To teach Power BI the official BGMI 10-Point System, I wrote custom DAX logic to calculate Match Points on the fly, and built a `Cumulative Points` measure utilizing `CALCULATE`, `SUM`, and `FILTER` to track momentum dynamically across the X-Axis.

### 🌐 Live Dashboard
🔗 **[WINNER BMPS.png]**