import requests
import json
import csv
from datetime import datetime
import time

# Infos API
def fetch_all_items_paginated(lang="", version=""):

    base_url = "https://api.api/api"

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept': 'application/json',
        'Referer': 'https:///',
        'Origin': 'https://',
    }

    all_items = []
    page = 0
    total_pages = None

    print(f"🔄 Début de la récupération des données...")
    print(f"📡 Endpoint: {base_url}")
    print()

    # URL avec pagination
    while True:
        url = f"{base_url}?lang={lang}&version={version}&page={page}&size=100"

        print(f"📄 Page {page + 1}{f'/{total_pages}' if total_pages else ''}... ", end='', flush=True)

        try:
            response = requests.get(url, headers=headers, timeout=15)

            if response.status_code == 200:
                data = response.json()

                # Partie extraction, si il y a du contenu alors on récup..
                if 'content' in data:
                    items = data['content']
                    all_items.extend(items)
                    print(f"✅ {len(items)} items récupérés (Total: {len(all_items)})")

                    # Infos de pagination
                    if total_pages is None and 'totalPages' in data:
                        total_pages = data['totalPages']
                        print(f"📊 Total de pages détecté: {total_pages}")

                    # Si c'est la dernière page
                    if data.get('last', False) or len(items) == 0:
                        print(f"\n✅ Toutes les pages récupérées!")
                        break

                    page += 1
                    time.sleep(0.5)  # Attention au time sleep, c'est important !!!

            # Erreurs
                else:
                    print(f"❌ Pas de contenu dans la réponse")
                    break

            elif response.status_code == 404:
                print(f"⚠️  Page inexistante - fin de pagination")
                break
            else:
                print(f"❌ Erreur {response.status_code}")
                break

        except Exception as e:
            print(f"❌ Erreur: {e}")
            break

    print(f"\n🎉 Total final: {len(all_items)} items récupérés!")
    return all_items

# Extracte les informations importantes (id, name etc)
def extract_item_info(items):

    if not items:
        print("❌ Pas d'items à extraire")
        return []

    extracted_items = []

    for item in items:
        extracted_item = {
            'id': item.get('id', ''),
            'name': item.get('name', ''),
            'icon': item.get('icon', ''),
            'type': item.get('type', ''),
            'auctionType': item.get('auctionType', ''),
            'codexType': item.get('codexType', ''),
            'attribute': item.get('attribute', ''),
            'attribute2': item.get('attribute2', ''),
            'lvl': item.get('lvl', ''),
            'color': item.get('color', ''),
            'price': item.get('price', ''),
            'sellPrice': item.get('sellPrice', ''),
            'description': item.get('description', ''),
            'reputationCost': item.get('reputationCost', ''),
            'classList': item.get('classList', ''),
        }
        extracted_items.append(extracted_item)

    print(f"📊 {len(extracted_items)} items extraits")
    return extracted_items

# Partie SAVE jSon
def save_to_json(data, filename):
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"💾 JSON: {filename} ({len(data)} items)")
        return filename
    except Exception as e:
        print(f"❌ Erreur JSON: {e}")
        return None

# CSV
def save_to_csv(items, filename):
    if not items:
        return None

    try:
        keys = items[0].keys()
        with open(filename, 'w', newline='', encoding='utf-8-sig') as f:  # utf-8-sig pour Excel
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(items)
        print(f"💾 CSV: {filename} ({len(items)} items)")
        return filename
    except Exception as e:
        print(f"❌ Erreur CSV: {e}")
        return None

# TXT
def save_to_txt(items, filename):
    if not items:
        return None

    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("=" * 100 + "\n")
            f.write("GFCodex Items Database\n")
            f.write(f"Généré le: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Total items: {len(items)}\n")
            f.write("=" * 100 + "\n\n")

            for i, item in enumerate(items, 1):
                f.write(f"[{i}/{len(items)}] ID: {item['id']} | {item['name']}\n")
                f.write(f"  Icône: {item['icon']}\n")
                f.write(f"  Type: {item['type']} | Color: {item['color']} | Level: {item['lvl']}\n")
                if item['description']:
                    f.write(f"  Description: {item['description']}\n")
                f.write("\n")

        print(f"💾 TXT: {filename} ({len(items)} items)")
        return filename
    except Exception as e:
        print(f"❌ Erreur TXT: {e}")
        return None

# Gestion des icônes, faudra match ce fichier avec les données du server plus tard
def save_icon_mapping(items, filename="gfcodex_icon_mapping.json"):
    mapping = {}
    for item in items:
        mapping[str(item['id'])] = {
            'name': item['name'],
            'icon': item['icon']
        }

    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(mapping, f, indent=2, ensure_ascii=False)
        print(f"💾 Mapping: {filename} (ID -> Name + Icon)")
        return filename
    except Exception as e:
        print(f"❌ Erreur mapping: {e}")
        return None
# Main
def main():

    print("=" * 100)
    print("🎮 API Complete Data Scraper")
    print("=" * 100)
    print()

    start_time = time.time()

    # Récupération de TOUTES les données avec pagination
    all_items = fetch_all_items_paginated(lang="", version="")

    if not all_items:
        print("\n❌ Aucune donnée récupérée")
        return

    # Extraction des informations
    print()
    print("=" * 100)
    print("📦 Extraction des informations...")
    print("=" * 100)
    items = extract_item_info(all_items)

    # Sauvegarde dans différents formats
    print()
    print("=" * 100)
    print("💾 Sauvegarde des données...")
    print("=" * 100)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    save_to_json(all_items, f"gfcodex_raw_{timestamp}.json")
    save_to_json(items, f"gfcodex_items_{timestamp}.json")
    save_to_csv(items, f"gfcodex_items_{timestamp}.csv")
    save_to_txt(items, f"gfcodex_items_{timestamp}.txt")
    save_icon_mapping(items, f"gfcodex_icon_map_{timestamp}.json")

    elapsed = time.time() - start_time

    print()
    print("=" * 100)
    print(f"✅ Scraping terminé en {elapsed:.1f} secondes!")
    print(f"📊 Total: {len(items)} items récupérés")
    print("=" * 100)

    # Statistiques
    print("\n📈 Statistiques:")
    print(f"  • Items avec icône: {sum(1 for i in items if i['icon'])}")
    print(f"  • Items avec nom: {sum(1 for i in items if i['name'])}")
    print(f"  • Types uniques: {len(set(i['type'] for i in items if i['type']))}")

    # Exemples
    print("\n📋 Aperçu des 10 premiers items:")
    print("-" * 100)
    for item in items[:10]:
        print(f"  [{item['id']:6}] {item['name']:40} | Icon: {item['icon']:10} | Type: {item['type']}")

if __name__ == "__main__":
    main()