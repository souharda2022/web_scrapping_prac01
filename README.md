# Web Scraping Project - Giggle.com.bd

This project demonstrates web scraping using **Selenium** to extract product information from **giggle.com.bd**, a leading e-commerce platform for home gadgets and kids' toys in Bangladesh.

## 📋 Project Overview

- **Target Website**: https://giggle.com.bd/
- **Tool**: Selenium WebDriver (Python)
- **Output**: CSV file with cleaned product data
- **Products Scraped**: 28+ products with names, prices, links, and image URLs

## 📦 Installation

### Prerequisites
- Python 3.8+
- Chrome/Chromium browser
- ChromeDriver (compatible with your Chrome version)

### Setup

1. Clone or download this repository
2. Install required dependencies:
```bash
pip install selenium pandas
```

3. Download ChromeDriver from [chromedriver.chromium.org](https://chromedriver.chromium.org/)
   - Ensure it's in your PATH or update the script path

## 🚀 Usage

Run the scraping script:
```bash
python main.py
```

The script will:
- Navigate to giggle.com.bd
- Extract product data (name, price, link, image URL)
- Save results to `giggle_products_clean.csv`
- Display results in the console

## 📊 Output

**CSV Columns:**
- **Product Name**: Name of the product
- **Price**: Price in Bengali Taka (৳)
- **Product Link**: Direct link to the product page
- **Image URL**: Product image URL

## 🎨 Viewing the Data

Open `giggle_products_clean.csv` with:
- **Excel** or any spreadsheet application
- **VS Code** with **Rainbow CSV** extension for better visualization

## 📝 Sample Data

| Product Name | Price | Product Link | Image URL |
|---|---|---|---|
| Kuromi Gift Box | 1,600৳ | https://giggle.com.bd/kuromi-gift-box | [...] |
| Professional Edition Large-Base Microscope | 1,449৳ | https://giggle.com.bd/professional-edition-large-base-microscope | [...] |
| Special Police Building Block Set | 399৳ | https://giggle.com.bd/special-police-liuhe-building-block-set-127-granules | [...] |

## 🛠️ Features

✅ Automated web scraping with Selenium  
✅ Dynamic content loading support  
✅ Duplicate removal  
✅ Clean CSV output  
✅ Error handling  
✅ Rainbow CSV compatible format  

## ⚠️ Notes

- The script includes delays to respect server load
- Dynamic content is loaded through scrolling
- Duplicate products are automatically removed
- Category pages are filtered out

## 📄 Files

- `main.py` - Main scraping script
- `giggle_products_clean.csv` - Cleaned product data (recommended)
- `giggle_products.csv` - Original raw data
- `README.md` - This file

## 🔄 Future Improvements

- [ ] Scrape additional product details (ratings, reviews)
- [ ] Implement pagination for all pages
- [ ] Add database storage option
- [ ] Create data visualization dashboard
- [ ] Schedule periodic scraping

## 📌 Disclaimer

This scraper is for educational purposes only. Please respect the website's `robots.txt` and terms of service before scraping. Always ensure you have permission to scrape data from websites.

## 👤 Author

Souharda - [GitHub Profile](https://github.com/souharda2022)

## 📧 Contact

For questions or suggestions, feel free to reach out or open an issue on GitHub.

---

**Happy Scraping! 🎉**
