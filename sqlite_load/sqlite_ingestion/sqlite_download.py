import requests
from pathlib import Path
import zipfile

url = 'https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip'
data_dir = Path('sqlite_data/sqlite_raw')

def download():  # Download the data from the UCI repository
    r = requests.get(url)
    data_dir.mkdir(parents=True, exist_ok=False)
    with open(data_dir / 'online_retail_ii.zip', 'wb') as f:
        f.write(r.content)
    print(f'Downloaded data to {data_dir / "online_retail_ii.zip"}')
    with zipfile.ZipFile(data_dir / 'online_retail_ii.zip', 'r') as my_zip: # Extract the downloaded file
        my_zip.extractall(data_dir)
    print(f'Extracted data to {data_dir}')
download()