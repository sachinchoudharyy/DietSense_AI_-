import os
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv

load_dotenv()

BASE_RAW_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../data/raw")
)

os.makedirs(BASE_RAW_DIR, exist_ok=True)


def scrape_harvard_nutrition():
    base_url = "https://nutritionsource.hsph.harvard.edu"
    sections = [
        "/healthy-eating/",
        "/vitamins/",
        "/carbohydrates/",
    ]

    texts = []

    for section in sections:
        url = base_url + section
        print(f"Scraping {url}")
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.content, "lxml")
        paragraphs = soup.find_all("p")
        texts.append("\n".join(p.text for p in paragraphs))

    with open(
        os.path.join(BASE_RAW_DIR, "harvard_nutrition.txt"),
        "w",
        encoding="utf-8"
    ) as f:
        f.write("\n\n".join(texts))

    print("Harvard nutrition data saved.")


def scrape_usda_food_data(query="healthy diet"):
    api_key = os.getenv("USDA_API_KEY")
    url = "https://api.nal.usda.gov/fdc/v1/foods/search"

    params = {
        "query": query,
        "pageSize": 10,
        "api_key": api_key,
    }

    response = requests.get(url, params=params)
    data = response.json()

    texts = []

    for food in data.get("foods", []):
        desc = food.get("description", "")
        nutrients = food.get("foodNutrients", [])
        nutrient_text = "\n".join(
            f"{n.get('nutrientName')} - {n.get('value')} {n.get('unitName')}"
            for n in nutrients
        )
        texts.append(f"{desc}\n{nutrient_text}")

    with open(
        os.path.join(BASE_RAW_DIR, "usda_food_data.txt"),
        "w",
        encoding="utf-8"
    ) as f:
        f.write("\n\n".join(texts))

    print("USDA food data saved.")


if __name__ == "__main__":
    scrape_harvard_nutrition()
    scrape_usda_food_data()
