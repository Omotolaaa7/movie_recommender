# Recommandation de films en Python

## Description

Ce projet propose un moteur simple de recommandation de films basé sur la similarité entre utilisateurs.
Le script charge un jeu de notes, calcule une matrice de similarité avec la similarité cosinus, puis recommande des films non encore notés par l'utilisateur.

## Objectif

Montrer une implémentation claire d'un système de recommandation collaboratif de base avec pandas et scikit-learn.

## Fichiers du projet

- day65.py : script principal de recommandation
- generate_movie_ratings.py : génération d'un dataset d'exemple
- movie_rating.csv : dataset de notes utilisateur/film

## Prérequis

- Python 3.8 ou supérieur
- pandas
- scikit-learn

## Installation

```bash
pip install -r requirements.txt
```

## Exécution

```bash
python day65.py
```

Le programme demande un identifiant utilisateur (entre 1 et 25) et affiche les recommandations triées.

## Structure fonctionnelle

- load_dataset(file_path) : charge le CSV en DataFrame
- calculate_similarity(matrix) : calcule la similarité utilisateur-utilisateur
- recommend_movies(user_id, ratings_matrix, user_similarity) : construit la liste de recommandations
- main() : orchestre l'exécution

## Limites actuelles

- Approche collaborative simple sans normalisation avancée
- Pas de séparation entraînement/évaluation
- Pas d'interface web

## Améliorations possibles

- Ajouter des métriques d'évaluation (Precision, Recall)
- Introduire un filtrage hybride (contenu + collaboratif)
- Créer une API Flask pour servir les recommandations
- Ajouter des tests unitaires sur les fonctions principales
