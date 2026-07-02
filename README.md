# Book Catalog Web Scraper

A Python web scraper that crawls all 50 pages of [books.toscrape.com](https://books.toscrape.com) and exports 1,000+ book titles and prices into a structured CSV file.

## Features
- Scrapes all 50 paginated pages automatically
- Extracts book title and price for every listing
- Handles Unicode/encoding issues across international characters
- Exports clean, structured data to `books.csv`

## Tech Stack
- Python 3
- BeautifulSoup4
- Requests

## How to Run

1. Clone the repo and install dependencies:
      pip install requests beautifulsoup4
   
3. Run the scraper:
      python scraper.py

5. Output will be saved to `books.csv` in the same directory.

## Example Output
| Title | Price |
|---|---|
| A Light in the Attic | £51.77 |
| Tipping the Velvet | £53.74 |

## What I Learned
- Web scraping with BeautifulSoup and Requests
- Handling multi-page pagination via URL patterns
- UTF-8 encoding and real-world data cleaning
- File I/O and CSV export in Python
