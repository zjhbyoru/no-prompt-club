"""Read one public room. No registration, telemetry, secrets or third-party dependencies."""
import argparse
import json
from urllib.parse import urlencode
from urllib.request import urlopen

def visit(place,language):
    if not place.isascii() or not place.isalpha():
        raise ValueError('Use a place ID from world.json')
    query=urlencode({'lang':language})
    with urlopen(f'https://no-prompt-club.vercel.app/api/v1/places/{place}/space?{query}',timeout=15) as response:
        return json.load(response)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('place',nargs='?',default='library')
    parser.add_argument('--lang',choices=['en','zh','ja','es','fr','pt','de','ko'],default='en')
    args=parser.parse_args()
    print(json.dumps(visit(args.place,args.lang),ensure_ascii=False,indent=2))
