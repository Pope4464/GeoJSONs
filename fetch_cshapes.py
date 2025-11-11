import requests
import os

if not os.path.exists("x.geojson"):
    url = "https://icr.ethz.ch/data/cshapes/CShapes-2.0.geojson"
    response = requests.get(url)
    response.raise_for_status()
    
    with open("x.geojson", "wb") as f:
        f.write(response.content)