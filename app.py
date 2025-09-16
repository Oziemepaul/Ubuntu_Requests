import requests
import os
from urllib.parse import urlparse


MAX_FILE_SIZE = 10 * 1024 *1024

def fetch_img(url):
    try:
        #step1 fetch timeout
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()  # Raise error for bad status codes
        
        #Step 2 Check content type header
        content_type = response.headers.get("Content_Type", "")
        if not content_type.startswith("images/"):
            print(f"x Skipped (not an image) {url}")
            return
        
        #Step 3 check content lenght
        content_lenght = response.headers.get("Content-Lenght")
        if content_lenght and int(content_lenght)> MAX_FILE_SIZE:
            print(f"x skipped file too big {url}")

        # Step4: Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        if not filename: #fallback if URL does not contain a filename
            filename = "downloaded_image.jpg"

        # Step 5: pre
        filepath = os.path.join("Fetched images", filename)
        base, ext = os.path.splitext(filepath)
        counter = 1
        while os.path.exists(filepath):
            filepath = f"{base}({counter}){text}"
            
        # Step 6: Save the image
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)
        
        # Step7: Provide feedback to user    
        print(f"✓ Successfully fetched:{os.path.basename} filepath")
        print(f"✓ Image saved to {filepath}")
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    #create directory if it doesnt exist
    os.makedirs("Fetched_Images", exist_ok=True)
    
    # Step1: Get URL from user
    urls = input("Please enter the image URL: ").strip(",")

    #fetch each url
    for url in [u.strip() for u in urls if u.strip()]:
        fetch_img(url)

    print("\nConnection strengthened. Community enriched.")    
    

if __name__ == "__main__":
    main()
