# API Data Collector

Un petit script pour la collecte et l'organisation de données via API REST.
![plot](./readme/plot.png)

## 🎯 Objectif

Ce projet permet de récupérer, structurer et exporter des données d'une API de manière automatisée et efficace. Il implémente un système complet de collecte avec pagination, extraction ciblée et export multi-format.

## 🏗 Architecture

### Composants principaux

- **Collecteur paginé** : Récupération séquentielle des données avec gestion automatique de la pagination
- **Extracteur de données** : Filtrage et structuration des informations pertinentes
- **Système d'export** : Sauvegarde dans multiples formats (JSON, CSV, TXT)
- **Gestionnaire de métadonnées** : Mapping et relations entre les entités

## 📊 Fonctionnalités

### 🔄 Collecte intelligente
- Pagination automatique avec détection de fin de dataset
- Gestion des erreurs et timeouts
- Respect des limites API avec throttling intégré
- Headers personnalisables pour l'authentification

### 🎛 Extraction ciblée
- Sélection de champs spécifiques selon les besoins
- Normalisation des données hétérogènes
- Conservation des métadonnées essentielles
- Gestion des relations entre entités

### 💾 Export multi-format
- **JSON** : Structure complète pour applications
- **CSV** : Format tableur avec encoding Excel
- **TXT** : Rapport lisible avec métriques
- **Mapping** : Relations et références croisées

## 🛠 Stack technique

- **Langage** : Python 3.7+
- **HTTP** : Requests avec sessions persistantes
- **Data** : JSON, CSV, structures natives
- **Encodage** : UTF-8 avec support Unicode étendu

## 📈 Métriques de qualité

- Suivi du taux de réussite par requête
- Mesure du volume de données traitées
- Détection des incohérences structurelles
- Rapport d'intégrité des exports


---
