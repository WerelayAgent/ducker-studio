import os
import urllib.request
import re

url_base = 'https://ducko.fun'
output_dir = 'C:\\Tools\\project crypto\\ducker'
html_file = os.path.join(output_dir, 'index.html')

os.makedirs(output_dir, exist_ok=True)

print(f"Downloading {url_base}/...")
req = urllib.request.Request(
    url_base + '/', 
    headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'}
)
try:
    with urllib.request.urlopen(req) as response:
        content = response.read().decode('utf-8')
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(content)
except Exception as e:
    print(f"Failed to download main HTML: {e}")
    exit(1)

def download_asset(path):
    if not path or path.startswith('http') or path.startswith('data:') or path.startswith('#'):
        return
    
    # Handle paths like ./assets/... or /assets/...
    if path.startswith('./'):
        local_path = path[2:]
    elif path.startswith('/'):
        local_path = path[1:]
    else:
        local_path = path
        
    import urllib.parse
    dl_url = f"{url_base}/{urllib.parse.quote(local_path)}"
    target_path = os.path.join(output_dir, local_path)
    
    os.makedirs(os.path.dirname(target_path) or output_dir, exist_ok=True)
    
    if os.path.exists(target_path):
        return
        
    print(f"Downloading {dl_url}...")
    req = urllib.request.Request(
        dl_url, 
        headers={'User-Agent': 'Mozilla/5.0'}
    )
    try:
        with urllib.request.urlopen(req) as response:
            with open(target_path, 'wb') as f:
                f.write(response.read())
    except Exception as e:
        print(f"Failed to download {dl_url}: {e}")

# Extract img srcs
for match in re.finditer(r'src="([^"]+)"', content):
    download_asset(match.group(1))

# Extract hrefs (CSS, favicon)
for match in re.finditer(r'href="([^"]+)"', content):
    href = match.group(1)
    if href.endswith('.css') or href.endswith('.png') or href.endswith('.ico') or href.endswith('.svg') or href.endswith('.woff2'):
        download_asset(href)

# Extract url() from inline styles
for match in re.finditer(r'url\(([^)]+)\)', content):
    src = match.group(1).strip("'\"")
    download_asset(src)

print("Asset scraping complete.")
