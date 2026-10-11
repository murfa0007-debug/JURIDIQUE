# Base de modèles juridiques

Ce dépôt contient une **collection de modèles de documents juridiques** prêts à être
remplis automatiquement. Il est destiné à être utilisé par un agent : celui-ci choisit
le modèle adapté à la demande, puis génère le document final en remplaçant les champs.

> Aucun document de ce dépôt ne contient d'information relative à une société, une
> personne ou un dossier réel. Toutes les données ont été remplacées par des champs
> à remplir de la forme `{{NOM_DU_CHAMP}}`.

---

## 1. Comment utiliser cette base

1. **Choisir la famille** : le dossier `MODELES/` est organisé en 10 familles
   (`01_Assemblees_generales`, `02_Constitution_et_statuts`, …).
2. **Choisir le type de document et la forme sociale** : chaque fichier est nommé
   `Type_de_document__Forme_sociale.docx`, par exemple
   `Proces_verbal_AGO__SARL.docx`.
3. **Relever les champs** : chaque fichier contient des marqueurs `{{CHAMP}}`.
   La liste exacte des champs de chaque modèle figure dans `index_modeles.csv`.
4. **Générer le document** : substituer chaque `{{CHAMP}}` par la valeur
   correspondante, puis enregistrer le document final. Deux aides sont fournies :
   - `manifest.json` : catalogue des modèles (famille, type, forme sociale, champs à
     remplir, nombre de documents d'origine représentés, marque `principal` pour la
     version la plus représentative de chaque couple type × forme) ;
   - `outils/remplir.py` : substitution automatique des champs
     (`python3 outils/remplir.py <modele.docx> valeurs.json sortie.docx --strict`).
   Le détail des 23 champs (type, format attendu, exemple, validation) est dans `champs.json`.

## 2. Champs disponibles

| Champ | Contenu attendu | Exemple de valeur |
|---|---|---|
| {{RAISON_SOCIALE}} | Dénomination sociale | SOCIETE EXEMPLE - SARL |
| {{NOM_PERSONNE}} | Nom et prénom, **sans civilité** (la civilité figure déjà dans le texte) | Jean DUPONT |
| {{NATIONALITE}} | Nationalité | marocaine |
| {{DATE_NAISSANCE}} | Date de naissance | 12.05.1975 |
| {{CIN}} | Numéro de carte d'identité nationale | BE 123456 |
| {{PASSEPORT}} | Numéro de passeport | AB1234567 |
| {{ADRESSE_PERSONNE}} | Adresse personnelle | 12 rue X, Casablanca |
| {{ADRESSE_SIEGE}} | Adresse du siège social | 45 bd Y, Casablanca |
| {{MONTANT}} | Montant ou somme en dirhams | 100.000,00 DHS |
| {{DATE}} | Date complète | 31 décembre 2024 |
| {{MOIS_ANNEE}} | Mois et année | juin 2024 |
| {{EXERCICE}} | Année de l'exercice social | 2023 |
| {{ANNEE}} | Année | 2024 (après « L'an », écrire en lettres : deux mille vingt-quatre) |
| {{RC}} | Numéro du registre de commerce | 12345 |
| {{ICE}} | Identifiant commun de l'entreprise | 001234567000012 |
| {{IDENTIFIANT_FISCAL}} | Identifiant fiscal | 12345678 |
| {{CNSS}} | Numéro d'affiliation CNSS | 1234567 |
| {{PATENTE}} | Numéro de patente | 12345678 |
| {{RIB}} | Relevé d'identité bancaire | 011 780 0000123456789012 34 |
| {{BANQUE}} | Nom de la banque | Banque Populaire |
| {{TELEPHONE}} | Téléphone ou fax | 0522 00 00 00 |
| {{EMAIL}} | Adresse électronique | contact@exemple.ma |
| {{SITE_WEB}} | Adresse du site web | www.exemple.ma |
| {{NUMERO_FACTURE}} | Numéro de facture ou de devis | 2024/012 |
| {{NUMERO_DEPOT}} | Numéro de dépôt ou de récépissé | 1234/2024 |
| {{CABINET}} | Nom du cabinet rédacteur | — |

## 3. Organisation du dépôt

```
MODELES/
├── 01_Assemblees_generales/        PV d'AGO, PV d'AGE, PV de CA, convocations,
│                                   feuilles de présence, assemblées constitutives
├── 02_Constitution_et_statuts/     statuts, actes constitutifs, annexes
├── 03_Capital/                     augmentations et réductions de capital,
│                                   bulletins de souscription et de renonciation
├── 04_Cessions_et_transmissions/   actes de cession de parts, successions
├── 05_Modifications_statutaires/   modification de statuts, transfert de siège,
│                                   prorogation, transformation
├── 06_Dissolution_et_fusion/       dissolution, liquidation, fusion, scission
├── 07_Formalites/                  dépôts légaux, publicités, déclarations de conformité
├── 08_Contrats/                    domiciliation, travail, bail, vente, maîtrise d'ouvrage
├── 09_Courriers_et_missions/       courriers, lettres de mission, factures, attestations
└── 10_Divers/                      procurations, nominations, divers
```

- `index_modeles.csv` — catalogue complet : pour chaque modèle, sa famille, son type,
  sa forme sociale, ses champs et le nombre de documents d'origine qu'il représente.
- `ETAT_DES_MODELES.md` — rapport d'état détaillé de la base de modèles.

## 4. Conventions de nommage

`Type_de_document__Forme_sociale.docx`

Lorsque plusieurs variantes de rédaction subsistent pour un même couple
type × forme sociale, elles sont suffixées `__v2`, `__v3`, `__v4`
(par ordre de fréquence d'utilisation dans le fonds d'origine).

## 5. Origine de la base

Cette base est issue de la consolidation d'un fonds d'archives juridiques de
8 589 fichiers produits entre 2000 et 2007. Les documents répétitifs ont été
regroupés : **5108 documents d'origine** ont été ramenés à
**316 modèles**. Les informations propres aux sociétés et aux personnes
(dénominations, noms, adresses, identifiants, montants, dates) ont été remplacées
par des champs. Une vérification automatique confirme qu'aucun nom de société,
de personne ou de cabinet ne subsiste dans les modèles.
