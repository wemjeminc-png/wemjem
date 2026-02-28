#!/usr/bin/env python3
"""
Phase 1 Keyword Research for Electrical Services - Fort Lauderdale
Uses SEMrush API to find buyer-intent keywords
Applies document filters and exports to CSV
"""

import os
import requests
import csv
from dotenv import load_dotenv
from datetime import datetime

# Load API key from .env file
load_dotenv('C:\\website\\KEY.env')
API_KEY = os.getenv('SEMRUSH_API_KEY')

if not API_KEY:
    print("ERROR: API key not found in C:\\website\\KEY.env")
    exit(1)

print("✓ API key loaded successfully")

# SEMrush API endpoint
SEMRUSH_API_URL = "https://api.semrush.com/analytics/v1/keywords/v2"

# Phase 1: Seed keywords (broad service terms for Fort Lauderdale)
SEED_KEYWORDS = [
    "electrician Fort Lauderdale",
    "electrical services Fort Lauderdale",
    "electrical contractor Fort Lauderdale"
]

# Document filters (from Master Architecture Document)
FILTERS = {
    'min_volume': 10,
    'max_kd': 40,
    'min_cpc': 5.0,
    'min_word_count': 3
}

print(f"\n📋 Phase 1 Keyword Research Configuration")
print(f"   Location: Fort Lauderdale, FL")
print(f"   Seed Keywords: {len(SEED_KEYWORDS)}")
print(f"   Filters Applied:")
print(f"     - Min Volume: {FILTERS['min_volume']} searches/month")
print(f"     - Max Keyword Difficulty: {FILTERS['max_kd']}")
print(f"     - Min CPC: ${FILTERS['min_cpc']}")
print(f"     - Min Word Count: {FILTERS['min_word_count']} words")

# Store all results
all_results = []

print(f"\n🔍 Querying SEMrush API...\n")

for seed_keyword in SEED_KEYWORDS:
    print(f"   Querying: '{seed_keyword}'")

    params = {
        'key': API_KEY,
        'phrase': seed_keyword,
        'country': 'us',
        'database': 'us',
        'limit': 100,
        'offset': 0
    }

    try:
        response = requests.get(SEMRUSH_API_URL, params=params)
        response.raise_for_status()

        data = response.json()

        if 'results' in data:
            results = data['results']
            print(f"      → Found {len(results)} keywords")

            for result in results:
                keyword = result.get('keyword', '')
                volume = int(result.get('search_volume', 0))
                kd = int(result.get('keyword_difficulty', 100))
                cpc = float(result.get('cpc', 0))
                word_count = len(keyword.split())

                # Apply filters
                if (volume >= FILTERS['min_volume'] and
                    kd <= FILTERS['max_kd'] and
                    cpc >= FILTERS['min_cpc'] and
                    word_count >= FILTERS['min_word_count']):

                    all_results.append({
                        'Keyword': keyword,
                        'Volume': volume,
                        'KD': kd,
                        'CPC': f"${cpc:.2f}",
                        'Word_Count': word_count,
                        'Intent': 'Transactional'  # Assumed for service keywords
                    })
        else:
            print(f"      ⚠ No results or error in response")

    except requests.exceptions.RequestException as e:
        print(f"   ❌ API Error: {e}")

# Sort by CPC (highest first) - top buyer intent
all_results.sort(key=lambda x: float(x['CPC'].replace('$', '')), reverse=True)

# Export to CSV
timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
output_file = f'C:\\website\\phase1_keywords_{timestamp}.csv'

if all_results:
    print(f"\n✅ Filtered Results: {len(all_results)} keywords meet criteria")
    print(f"\n📊 Top 10 Keywords by CPC (Buyer Intent):\n")

    # Display top 10
    for i, result in enumerate(all_results[:10], 1):
        print(f"   {i}. {result['Keyword']}")
        print(f"      Volume: {result['Volume']} | KD: {result['KD']} | CPC: {result['CPC']}")

    # Save all to CSV
    with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['Keyword', 'Volume', 'KD', 'CPC', 'Word_Count', 'Intent']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(all_results)

    print(f"\n💾 Full results saved to: {output_file}")
    print(f"\n📈 Recommendation: Target top 5-10 keywords by CPC for Phase 1 pillar pages")

else:
    print(f"\n❌ No keywords found matching criteria. Check API key and filters.")
