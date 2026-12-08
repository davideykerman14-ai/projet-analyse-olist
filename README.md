# Analyse des ventes d'une place de marché brésilienne (Olist)

Mini-projet noté — Python, analyse de données (pandas, matplotlib).
Auteur : David Eykerman (travail individuel) · Formation : HETIC, Intelligence Artificielle & Data.

On analyse les 99 441 commandes passées entre 2016 et 2018 sur la place de marché brésilienne **Olist** :
évolution des ventes, catégories, délais de livraison, satisfaction client et paiements.

## Questions posées

1. **Évolution** : comment évoluent les commandes et le chiffre d'affaires de mois en mois ?
2. **Catégories** : quelles catégories génèrent le plus de chiffre d'affaires ?
3. **Livraison** : les délais et les retards varient-ils selon l'État du client ?
4. **Satisfaction** : un retard de livraison dégrade-t-il la note client ?
5. **Paiement** : quels moyens de paiement, et le paiement en plusieurs fois dépend-il du montant ?

## Données

- **Source** : *Brazilian E-Commerce Public Dataset by Olist*, Kaggle — <https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce>
- **Licence** : CC BY-NC-SA 4.0 (usage non commercial, attribution à Olist, partage dans les mêmes conditions), d'après la fiche du jeu ; usage ici strictement pédagogique.
- **Contenu utilisé** : 7 fichiers CSV (commandes, articles, paiements, avis, produits, clients, vendeurs), de 3 095 à 112 650 lignes, dans `data/raw/`.
  Le fichier de géolocalisation (61 Mo) n'est pas utilisé et n'est pas versionné ; la table de traduction des catégories est **construite pour ce projet** (`data/reference/`).
- **Jointures** : articles ← commandes ← produits ← traduction ← clients ← vendeurs, et commandes ← paiements agrégés ← avis ; chacune est contrôlée (nombre de lignes avant / après) dans le notebook 04.
- Les données brutes sont versionnées dans le dépôt. Pour les retélécharger : télécharger l'archive depuis la page Kaggle ci-dessus (compte gratuit), puis copier les CSV dans `data/raw/`.

## Structure du dépôt

```
projet-analyse-olist/
├── README.md
├── requirements.txt          # versions exactes des bibliothèques
├── data/
│   ├── raw/                  # CSV d'origine (non modifiés)
│   ├── reference/            # table de traduction des catégories (construite)
│   └── processed/            # tables nettoyées, journal de nettoyage, résultats (générés)
├── notebooks/                # à exécuter dans l'ordre 01 → 06
│   ├── 01_questions_et_chargement.ipynb
│   ├── 02_nettoyage.ipynb
│   ├── 03_exploration.ipynb
│   ├── 04_jointures_et_agregations.ipynb
│   ├── 05_analyse_temporelle.ipynb
│   └── 06_conclusions.ipynb
├── src/                      # fonctions partagées (chargement typé, style des graphiques, formats)
└── figures/                  # graphiques exportés par les notebooks
```

## Reproduire l'analyse

Python 3.11 ou plus récent (pandas 3 l'exige).

```bash
python -m venv .venv
source .venv/bin/activate          # Windows : .venv\Scripts\activate
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace notebooks/0*.ipynb   # ou « Restart & Run All » dans VS Code
```

Chaque notebook passe *Restart and Run All* ; ils sont numérotés dans l'ordre d'exécution (le 02 produit les tables lues par les suivants).

## Démarche

| Étape | Notebook | Ce qui est fait |
|---|---|---|
| Questions | 01 | 5 questions métier, définitions (CA, délai, retard) |
| Chargement | 01 | Typage dès la lecture (dates, catégories, codes postaux en texte), inspection complète, contrôle des clés |
| Nettoyage | 02 | Journal chiffré de 23 contrôles et traitements ; seules 2 opérations suppriment des lignes |
| Exploration | 03 | Comptages, filtres, tris, distributions |
| Agrégations + jointures | 04 | `groupby`, `crosstab`, jointures contrôlées |
| Temps | 05 | Analyse par mois, par jour, par jour de semaine et par heure |
| Conclusions | 06 | Une réponse par question, puis les limites |

Le journal de nettoyage complet est dans `data/processed/journal_nettoyage.csv` (table, problème, nombre de lignes, traitement, justification).

## Résultats

### 1 · Évolution des ventes
![Évolution mensuelle](figures/09_evolution_mensuelle.png)

Les commandes passent de 787 (janvier 2017) à 6 421 (août 2018). À périodes comparables (janvier-août), les commandes augmentent de **137 %** et le chiffre d'affaires de **138 %** entre 2017 et 2018.
Le pic est en **11/2017** (7 423 commandes) : le Black Friday du 24 novembre 2017 compte à lui seul 1 166 commandes, contre une médiane de 186 par jour ce mois-là.

![Jour et heure](figures/10_jour_heure.png)

76 % des commandes sont passées entre 10 h et 22 h ; le jour le plus actif est le lundi, le plus calme le samedi.

### 2 · Catégories
![CA par catégorie](figures/04_ca_par_categorie.png)

**health_beauty** est la première catégorie (9.3 % du CA), devant watches_gifts et bed_bath_table. Les 5 premières catégories font 40 % du CA sur 74 : un chiffre d'affaires concentré, mais sans catégorie dominante.

### 3 · Livraison
![Délai par État](figures/05_delai_par_etat.png)

Délai médian national : 10.2 jours, 8.1 % de commandes en retard. Il varie de 7.2 jours (SP) à 25.9 jours (AM).

![Retards par mois](figures/11_retards_par_mois.png)

Le taux de retard est d'environ 5 % en temps normal mais atteint 11/2017 (14,3 %), 02/2018 (16,0 %), 03/2018 (21,4 %) pour trois mois particuliers.

### 4 · Satisfaction
![Avis négatifs selon le retard](figures/06_avis_negatifs_selon_retard.png)

Note moyenne de 4.29 pour les commandes à l'heure, contre 1.73 au-delà de 7 jours de retard (78 % d'avis négatifs contre 9 %). Association forte, causalité non démontrée.

### 5 · Paiement
![Moyens de paiement](figures/07_moyens_de_paiement.png)
![Paiement en plusieurs fois](figures/08_paiement_en_plusieurs_fois.png)

Carte bancaire : 75.5 % des commandes, boleto : 19.9 %. Le paiement en plusieurs fois passe de 42 % (commandes les moins chères) à 89 % (les plus chères).

### Autres graphiques d'exploration
![Délais](figures/01_distribution_delais.png)
![Prix](figures/02_distribution_prix.png)
![Notes](figures/03_repartition_notes.png)

## Limites

- Une seule place de marché, entre 2016 et 2018 ; 2016 et septembre-octobre 2018 sont quasi vides et exclus des séries mensuelles.
- Le chiffre d'affaires est la somme des prix catalogue des articles (hors frais de port et remises) : ce n'est pas le revenu d'Olist.
- Les retards sont mesurés par rapport à une date estimée fixée par la plateforme ; seules les commandes livrées sont analysées.
- Les notes viennent des clients qui répondent à l'enquête (768 commandes sans avis) : biais probable ; le lien retard → note est une association.
- Une commande peut combiner plusieurs moyens de paiement : on retient le principal.
- Certains États ont très peu de commandes (minimum 41) : leurs délais sont moins fiables.
- La table de traduction des catégories est construite pour le projet, pas celle fournie par Kaggle.

## Remerciements

Données : Olist, via Kaggle.
