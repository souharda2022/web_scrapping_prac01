from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time
import re

# Initialize the WebDriver
driver = webdriver.Chrome()

try:
    # Navigate to the website
    print("Loading website...")
    driver.get("https://giggle.com.bd/")
    
    # Wait for the page to load
    time.sleep(5)
    
    # Scroll to load dynamic content
    for i in range(3):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
    
    # Initialize list to store product data
    products = []
    
    # Find all product containers with specific structure
    product_containers = driver.find_elements(By.XPATH, "//div[contains(@class, 'product') and .//img and .//a]")
    
    print(f"Found {len(product_containers)} product containers")
    
    for idx, container in enumerate(product_containers[:40]):  # Limit to 40
        try:
            # Get the product link
            try:
                link_elem = container.find_element(By.XPATH, ".//a[contains(@href, 'giggle.com.bd')]")
                product_link = link_elem.get_attribute("href")
            except:
                continue
            
            # Skip category links and invalid links
            if any(x in product_link for x in ['/account', '/information', '/search', '#']):
                continue
            
            # Get product image and alt text
            try:
                img = container.find_element(By.TAG_NAME, "img")
                image_url = img.get_attribute("src")
                alt_text = img.get_attribute("alt") or ""
            except:
                continue
            
            # Extract product name
            product_name = alt_text.strip()
            if not product_name or len(product_name) < 3:
                product_name = link_elem.text.strip().split('\n')[0]
            
            if not product_name or len(product_name) < 2:
                continue
            
            # Extract price
            container_text = container.text
            prices = re.findall(r'[\d,]+৳', container_text)
            price = prices[0] if prices else "N/A"
            
            # Avoid duplicates and invalid entries
            if product_link and "giggle.com.bd" in product_link and len(product_name) > 2:
                products.append({
                    'Product Name': product_name,
                    'Price': price,
                    'Product Link': product_link,
                    'Image URL': image_url
                })
                print(f"[{len(products)}] {product_name[:50]} - {price}")
        
        except Exception as e:
            continue
    
    # Create a DataFrame
    if len(products) > 0:
        df = pd.DataFrame(products)
        
        # Remove duplicates by product link
        df = df.drop_duplicates(subset=['Product Link'], keep='first')
        # Remove category pages and invalid entries
        df = df[~df['Product Name'].isin(['Toys', "Kids' World", 'Baby Care', 'Home & Kitchen', 'Stationery', 
                                          'Educational Toys', 'Plush Toys', 'Soap Dispensers'])]
        
        # Save to CSV
        csv_filename = "giggle_products_clean.csv"
        df.to_csv(csv_filename, index=False, encoding='utf-8')
        print(f"\n✓ Data saved to {csv_filename}")
        print(f"✓ Total unique products: {len(df)}\n")
        
        # Display the data
        print("="*150)
        print("SCRAPED PRODUCTS - Open with Rainbow CSV Extension for better visualization")
        print("="*150)
        print(df.to_string(index=False))
        print("="*150)
    else:
        print("No products found!")
    
finally:
    # Close the browser
    driver.quit()
    print("\nBrowser closed. Scraping completed!")
