import json
import csv

# Script amélioré pour automatiser un scan réseau (simulation car python-nmap n'est pas disponible ici)
# Nous allons générer un exemple de structure de données comme si le scan avait été effectué.

# Exemple de résultats simulés
network_range = "192.168.1.0/24"
results = [
    {"ip": "192.168.1.1", "status": "up", "hostname": "router", "os": "Linux 3.X"},
    {"ip": "192.168.1.10", "status": "up", "hostname": "desktop", "os": "Windows 10"},
    {"ip": "192.168.1.15", "status": "up", "hostname": "", "os": "OS inconnu"}
]

# Afficher un résumé
print(f"\n🔍 Scan du réseau {network_range} terminé.")
print(f"Nombre d'hôtes détectés : {len(results)}\n")

# Affichage lisible
table_header = f"{'Adresse IP':<15} {'État':<10} {'Nom d\'hôte':<15} {'OS':<20}"
print(table_header)
print("-" * len(table_header))
for r in results:
    print(f"{r['ip']:<15} {r['status']:<10} {r['hostname']:<15} {r['os']:<20}")

# Exporter en CSV
csv_file = "network_scan_results.csv"
with open(csv_file, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Adresse IP", "État", "Nom d'hôte", "Système d'exploitation"])
    for r in results:
        writer.writerow([r['ip'], r['status'], r['hostname'], r['os']])

# Exporter en JSON
json_file = "network_scan_results.json"
with open(json_file, "w") as f:
    json.dump(results, f, indent=4)

print(f"\n✅ Résultats exportés en : {csv_file} et {json_file}")
