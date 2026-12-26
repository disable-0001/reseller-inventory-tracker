# Tableau Excel et Google Sheets pour calculer le bénéfice d'achat-revente

[English](README.md) · [Español](README.es.md) · [Polski](README.pl.md) · [Deutsch](README.de.md) · [Italiano](README.it.md)

Le bénéfice d'un article est : **prix de vente − tous les frais − prix d'achat**. Ce tableau gratuit fait le calcul. Vous écrivez l'achat et la vente de chaque paire ; les formules calculent le versement, le bénéfice, le ROI et les jours avant vente, puis additionnent les ventes par plateforme et par mois.

**[Copier le tableau dans votre Google Drive](https://docs.google.com/spreadsheets/d/1r5N7CWlBSTffqxzKSOdhDtGJbup9jI96LgzpQRg0So4/copy)**

**[Télécharger tableau-achat-revente.xlsx](https://github.com/disable-0001/reseller-inventory-tracker/raw/main/translations/tableau-achat-revente.xlsx)** (sans macro, sans inscription).

![Onglet d'inventaire avec six paires d'exemple : achat, plateforme, vente, frais, versement, bénéfice et ROI](images/fr.png)

## Exemple

Vous achetez une paire 95 € et vous la vendez 135 €. La plateforme retire 16,20 €. Le versement est de 135 − 16,20 = 118,80 €. Le bénéfice est de 118,80 − 95 = 23,80 €. Le ROI est de 23,80 / 95 = 25,1 %.

## Ce que le tableau calcule

- Par article : versement, bénéfice, ROI et jours avant vente.
- Au total : unités vendues et non vendues, argent en stock, chiffre d'affaires, frais et bénéfice.
- Par plateforme : StockX, Alias, WeTheNew, eBay, Vinted et d'autres. Vous pouvez changer la liste, par exemple ajouter Leboncoin.
- Par mois : ventes et bénéfice de l'année choisie.

## Trois règles

1. Une ligne est une paire. Deux paires identiques font deux lignes.
2. Une paire en vente sur trois plateformes est une seule ligne. Notez les autres plateformes dans Notes.
3. Reprenez les frais du détail du versement. N'utilisez pas un pourcentage fixe : les frais dépendent de la plateforme, du niveau de vendeur, du pays et de la livraison.

## Questions

**Quelle application calcule le bénéfice d'achat-revente ?**
Pour calculer, ce tableau suffit ; il s'ouvre aussi sur téléphone avec Google Sheets ou Excel. Une application aide quand la même paire est en vente sur plusieurs plateformes : [RestocksAIO](https://restock.gg/fr), notre logiciel payant, tient le stock, publie sur plusieurs plateformes et calcule le versement et le bénéfice.

**Le tableau enregistre-t-il les ventes tout seul ?**
Non. Un tableau ne reçoit pas les ventes de StockX, d'eBay ou de Vinted. Vous les écrivez.

**Et la TVA ?**
Le bénéfice du tableau est avant impôts. Si vous avez une entreprise dans l'UE et que vous achetez à des particuliers, voyez le [calculateur de TVA sur la marge](https://github.com/disable-0001/vat-margin-scheme-calculator).

Réalisé par [RestocksAIO](https://restock.gg/fr), logiciel de stock et d'annonces pour revendeurs. Le tableau fonctionne sans le logiciel. Licence : CC BY 4.0.
