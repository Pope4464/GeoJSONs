import json
import re
from pathlib import Path
from collections import defaultdict

# Part 1: Split x.geojson into year files
input_file = Path('x.geojson')
output_dir = Path('cshapes_conversion')
output_dir.mkdir(exist_ok=True)

with open(input_file) as f:
    data = json.load(f)

# Find year range
years = [f['properties'].get('gwsyear') for f in data['features'] if f['properties'].get('gwsyear')]
min_year = min(years)
max_year = max([f['properties'].get('gweyear') or 3000 for f in data['features'] if f['properties'].get('gwsyear')])

# Generate years ending in 6 as the first year listed is 1886
target_years = [y for y in range(min_year, max_year + 1) if y % 10 == 6]

# Split by years
for year in target_years:
    features = []
    for f in data['features']:
        props = f['properties']
        start = props.get('gwsyear')
        end = props.get('gweyear')
        if start and (start <= year <= (end or 3000)):
            features.append(f)
    
    if features:
        with open(output_dir / f'world_{year}.geojson', 'w') as f:
            json.dump({'type': 'FeatureCollection', 'features': features}, f, indent=2)
        print(f'Saved world_{year}.geojson: {len(features)} features')

# Part 2: Analyze files
countries_by_year = {}
for file in sorted(output_dir.glob('world_*.geojson')):
    year = int(re.search(r'(\d{4})', file.name).group(1))
    with open(file) as f:
        data = json.load(f)
    countries = {feat['properties'].get('cntry_name', 'Unknown') for feat in data['features']}
    countries_by_year[year] = countries

# Generate report
country_years = defaultdict(list)
for year, countries in countries_by_year.items():
    for country in countries:
        country_years[country].append(year)

report = []
report.append("CShapes Conversion - Country Analysis\n")
report.append(f"Total unique countries: {len(country_years)}\n")
report.append("Countries by year:\n")
for year in sorted(countries_by_year.keys()):
    report.append(f"{year}: {len(countries_by_year[year])} countries\n")
    for country in sorted(countries_by_year[year]):
        report.append(f"  - {country}\n")

with open(output_dir / 'country_analysis.txt', 'w') as f:
    f.writelines(report)
print(f"\nReport saved to {output_dir / 'country_analysis.txt'}")
