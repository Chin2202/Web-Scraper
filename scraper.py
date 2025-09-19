import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_books():
    """
    Scrapes book titles, prices, and availability from 'books.toscrape.com'
    and saves the data to a CSV file.
    """
    # 1. Send an HTTP GET request to the URL
    url = "http://books.toscrape.com/"
    try:
        response = requests.get(url)
        # Raise an exception for bad status codes (4xx or 5xx)
        response.raise_for_status()
        print(f"Successfully fetched the webpage: {url}")
    except requests.exceptions.RequestException as e:
        print(f"Error fetching the URL: {e}")
        return

    # 2. Parse the HTML content using BeautifulSoup
    soup = BeautifulSoup(response.content, 'html.parser')

    # 3. Extract the book data
    books_data = []
    # Find all article elements with the class 'product_pod'
    book_articles = soup.find_all('article', class_='product_pod')

    for book in book_articles:
        # Extract the title from the h3 tag's a element's title attribute
        title = book.h3.a['title']

        # Extract the price from the p element with the class 'price_color'
        price_text = book.find('p', class_='price_color').text
        # Remove the currency symbol (£) to store as a float later if needed
        price = price_text.replace('£', '')

        # Extract availability from the p element with the class 'instock availability'
        availability = book.find('p', class_='instock availability').text.strip()

        # Append the extracted data as a dictionary to our list
        books_data.append({
            'Title': title,
            'Price': price,
            'Availability': availability
        })

    print(f"Scraped data for {len(books_data)} books.")

    # 4. Save the scraped data into a CSV file using pandas
    if books_data:
        df = pd.DataFrame(books_data)
        # The 'index=False' argument prevents pandas from writing row indices into the CSV
        df.to_csv('scraped_books.csv', index=False)
        print("Data successfully saved to scraped_books.csv")
    else:
        print("No data was scraped.")

# Run the scraper function
if __name__ == "__main__":
    scrape_books()