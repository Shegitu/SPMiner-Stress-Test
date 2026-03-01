import os
import requests
import gzip
import shutil

os.makedirs("datasets/raw", exist_ok=True)

datasets = {
    "facebook": "https://snap.stanford.edu/data/facebook_combined.txt.gz",
    "amazon": "https://snap.stanford.edu/data/bigdata/communities/com-amazon.ungraph.txt.gz"
}

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

for name, url in datasets.items():
    gz_path = f"datasets/raw/{name}.txt.gz"
    txt_path = f"datasets/raw/{name}.txt"

    # Skip Amazon download if manually downloaded
    if name == "amazon" and os.path.exists(gz_path):
        print(f"Amazon dataset already downloaded, skipping download.")
    else:
        print(f"Downloading {name}...")
        r = requests.get(url, headers=headers, stream=True)
        r.raise_for_status()
        with open(gz_path, 'wb') as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)

    # Extract
    print(f"Extracting {name}...")
    with gzip.open(gz_path, 'rb') as f_in:
        with open(txt_path, 'wb') as f_out:
            shutil.copyfileobj(f_in, f_out)

print("All downloads and extraction completed.")