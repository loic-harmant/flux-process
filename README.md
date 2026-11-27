# Traitement des flux de CO₂ et de CH₄

Ce dépôt contient un script Python qui calcule des flux de CO₂ et de CH₄ à partir de mesures enregistrées dans un classeur Excel. Il regroupe ensuite les résultats par date et par type de culture — blé pérenne (`K`) et blé annuel (`C`) — puis trace leur évolution au cours de l’année 2025.

## Aperçu des résultats

### Évolution des flux de CO₂

![Évolution des flux de CO₂ au cours du temps](images/Evolution%20of%20CO2%20fluxes%20over%20time.png)

### Évolution des flux de CH₄

![Évolution des flux de CH₄ au cours du temps](images/Evolution%20of%20CH4%20fluxes%20over%20time.png)

### Classeur de calcul des flux

Les captures ci-dessous montrent les classeurs Excel utilisés comme source et comme destination des résultats.

![Capture du classeur Excel Calc Fluxes](images/Screenshot%20of%20Excel%20workbook_Calc%20Fluxes.jpg)

![Capture du classeur Excel Fluxes](images/Screenshot%20of%20Excel%20workbook_Fluxes.jpg)

## Fonctionnement

Le script `Flux program.py` (`Flux program.py`) :

1. lit les feuilles du classeur de mesures `Fluxes.xlsx` ;
2. sélectionne les relevés entre 60 et 120 secondes, puis ajuste une droite aux séries temporelles de CO₂ et de CH₄ lorsque la mesure à 121 secondes est atteinte ;
3. calcule les flux à partir de la pente, du volume de la chambre et de sa surface, puis écrit les résultats dans la feuille `Calc fluxes` de `Calc Fluxes.xlsx` ;
4. calcule les moyennes journalières par type de culture (`K` ou `C`) ;
5. produit les graphiques des flux moyens de CO₂ et de CH₄.

Les constantes utilisées dans le script sont : `R = 8.314`, `P = 101325`, `V = 0.005`, `A = 0.018` et `T = 287`. Les unités des flux affichés sont µmol·m⁻²·s⁻¹ pour le CO₂ et nmol·m⁻²·s⁻¹ pour le CH₄.

## Prérequis

- Python 3
- Les bibliothèques Python `openpyxl`, `numpy` et `matplotlib`
- Les deux classeurs Excel d’entrée, placés dans le répertoire depuis lequel le script est lancé :
  - `Fluxes.xlsx`, avec les feuilles de données ;
  - `Calc Fluxes.xlsx`, contenant une feuille nommée `Calc fluxes`.

Les classeurs Excel ne sont pas inclus dans ce dépôt. Le script s’attend à trouver, à partir de la ligne 4 des feuilles de `Fluxes.xlsx`, le temps en secondes en colonne A, le repère de mesure en colonne B, le CO₂ brut en colonne C et le CH₄ brut en colonne D. Les repères doivent être renseignés dans un format compatible avec leur regroupement par date et par type (`K` ou `C`).

## Installation et exécution

Installez les dépendances :

```bash
python -m pip install openpyxl numpy matplotlib
```

Placez les deux classeurs requis dans le répertoire courant, puis lancez :

```bash
python "Flux program.py"
```

Le script met à jour `Calc Fluxes.xlsx` et enregistre deux graphiques dans le répertoire courant. Les images d’aperçu présentes dans `images/` sont des fichiers déjà fournis par le dépôt.

## Structure du dépôt

```text
.
├── Flux program.py
├── README.md
└── images/
    ├── Evolution of CO2 fluxes over time.png
    ├── Evolution of CH4 fluxes over time.png
    ├── Screenshot of Excel workbook_Calc Fluxes.jpg
    └── Screenshot of Excel workbook_Fluxes.jpg
```

## Licence

Consultez le fichier [LICENSE](LICENSE) pour les informations relatives à la licence.
