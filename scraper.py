from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

def create_driver():
    options = webdriver.ChromeOptions()
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                         'AppleWebKit/537.36 (KHTML, like Gecko) '
                         'Chrome/120.0.0.0 Safari/537.36')
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    return driver

def scrape_page(driver):
    movies = []
    WebDriverWait(driver, 15).until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, '.ipc-metadata-list-summary-item')
        )
    )
    movie_cards = driver.find_elements(
        By.CSS_SELECTOR, '.ipc-metadata-list-summary-item'
    )
    print(f"  Found {len(movie_cards)} movies on this page...")

    for card in movie_cards:
        try:
            name = card.find_element(
                By.CSS_SELECTOR, '.ipc-title__text'
            ).text.strip()
            if '. ' in name:
                name = name.split('. ', 1)[1]

            try:
                storyline = card.find_element(
                    By.CSS_SELECTOR, '.ipc-html-content-inner-div'
                ).text.strip()
            except NoSuchElementException:
                storyline = "No storyline available"

            if name and storyline != "No storyline available":
                movies.append({'Movie Name': name, 'Storyline': storyline})
                print(f"  ✅ {name}")

        except Exception as e:
            print(f"  ⚠️ Skipped: {e}")
            continue

    return movies

def scrape_all_pages(max_pages=5):
    BASE_URL = (
        "https://www.imdb.com/search/title/?"
        "title_type=feature&"
        "release_date=2024-01-01,2024-12-31&"
        "sort=num_votes,desc&"
        "count=50"
    )
    driver = create_driver()
    all_movies = []

    try:
        for page_num in range(1, max_pages + 1):
            print(f"\n📄 Scraping Page {page_num}...")
            driver.get(BASE_URL)
            time.sleep(3)

            page_movies = scrape_page(driver)
            all_movies.extend(page_movies)
            print(f"  Page {page_num} done. Total: {len(all_movies)} movies")

            try:
                next_btn = driver.find_element(
                    By.CSS_SELECTOR,
                    'button.ipc-btn[data-testid="paginator-page-next"]'
                )
                if next_btn.is_enabled():
                    driver.execute_script("arguments[0].click();", next_btn)
                    time.sleep(3)
                else:
                    print("  No more pages.")
                    break
            except NoSuchElementException:
                print("  No Next button — stopping.")
                break

    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        driver.quit()

    return all_movies

def save_to_csv(movies, filename='movies.csv'):
    if not movies:
        print("❌ No movies to save!")
        return
    df = pd.DataFrame(movies)
    df.drop_duplicates(subset=['Movie Name'], inplace=True)
    df = df[df['Storyline'].str.len() > 20]
    df.to_csv(filename, index=False, encoding='utf-8')
    print(f"\n✅ Saved {len(df)} movies to '{filename}'")
    print(df.head())

if __name__ == '__main__':
    print("🎬 Starting IMDb Scraper...")
    movies = scrape_all_pages(max_pages=5)
    save_to_csv(movies, 'movies.csv')
    print("\n🎉 Done! movies.csv is ready.")