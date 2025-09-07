import os
import requests
from urllib.parse import urlparse

def fetch_image(url):
    try:
        # Fetch the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  # If URL has no filename
            filename = "downloaded_image.jpg"

        # Ensure save directory exists
        save_dir = "Fetched_Images"
        os.makedirs(save_dir, exist_ok=True)

        # Avoid duplicates by renaming if file exists
        filepath = os.path.join(save_dir, filename)
        base, ext = os.path.splitext(filename)
        counter = 1
        while os.path.exists(filepath):
            filepath = os.path.join(save_dir, f"{base}_{counter}{ext}")
            counter += 1

        # Save the image
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}\n")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error while fetching {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred with {url}: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Request multiple URLs from user
    urls = input("Enter the URLs of the images you want to fetch (separated by spaces): ").split()

    for url in urls:
        fetch_image(url)

    print("Connection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
