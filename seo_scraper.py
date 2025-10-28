import requests
from bs4 import BeautifulSoup
import csv
from datetime import datetime


def analyze_page(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')

        title = soup.title.string.strip() if soup.title else "No Title Found"
        meta_desc = soup.find("meta", attrs={"name": "description"})
        meta_desc = meta_desc["content"].strip(
        ) if meta_desc else "No Description Found"
        h1 = soup.find("h1")
        h1_text = h1.get_text(strip=True) if h1 else "No H1 Found"

        return {"URL": url, "Title": title, "Meta Description": meta_desc, "H1 Tag": h1_text}

    except Exception as e:
        print(f"❌ Error analyzing {url}: {e}")
        return {"URL": url, "Title": "Error", "Meta Description": "Error", "H1 Tag": str(e)}


def analyze_from_file(input_file):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    output_file = f"seo_results_{timestamp}.csv"
    results = []

    try:
        with open(input_file, "r") as f:
            urls = [line.strip() for line in f.readlines() if line.strip()]
    except FileNotFoundError:
        print(f"❌ Could not find file: {input_file}")
        return

    print(f"🌐 Analyzing {len(urls)} URLs from {input_file}...\n")

    for url in urls:
        result = analyze_page(url)
        results.append(result)

    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f, fieldnames=["URL", "Title", "Meta Description", "H1 Tag"])
        writer.writeheader()
        writer.writerows(results)

    print(f"\n📁 Results saved to {output_file} successfully!")


print("🔍 SEO Data Scraper")
input_file = input("Enter the path to your URLs file (e.g., urls.txt): ")
analyze_from_file(input_file)
