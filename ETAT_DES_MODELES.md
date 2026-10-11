# État de la base de modèles juridiques

**316 modèles** · issus de la consolidation de **5108 documents** du fonds d'origine (8 589 fichiers, 2000-2007)

## 1. Répartition par famille

| Famille | Modèles | Part |
|---|---:|---:|
| Assemblées générales et conseils (`01_Assemblees_generales`) | 69 | 22 % |
| Constitution et statuts (`02_Constitution_et_statuts`) | 26 | 8 % |
| Capital (`03_Capital`) | 23 | 7 % |
| Cessions et transmissions (`04_Cessions_et_transmissions`) | 12 | 4 % |
| Modifications statutaires (`05_Modifications_statutaires`) | 7 | 2 % |
| Dissolution et fusion (`06_Dissolution_et_fusion`) | 19 | 6 % |
| Formalités (`07_Formalites`) | 33 | 10 % |
| Contrats (`08_Contrats`) | 26 | 8 % |
| Courriers et missions (`09_Courriers_et_missions`) | 42 | 13 % |
| Divers (`10_Divers`) | 59 | 19 % |
| **Total** | **316** | **100 %** |

## 2. Répartition par type de document

| Type de document | Modèles | Documents d'origine représentés |
|---|---:|---:|
| Autre | 22 | 189 |
| Courrier / lettre | 22 | 301 |
| Nomination / mandat | 22 | 903 |
| Statuts | 22 | 167 |
| Convocation | 18 | 341 |
| Depot legal / publicite | 18 | 301 |
| Proces-verbal CA | 16 | 164 |
| Declaration de conformite | 15 | 275 |
| Proces-verbal AGE | 15 | 230 |
| Augmentation de capital | 14 | 66 |
| Proces-verbal AGO | 13 | 394 |
| Procuration / pouvoir | 13 | 324 |
| Dissolution / liquidation | 12 | 185 |
| Contrat de domiciliation | 11 | 115 |
| Acte de cession de parts | 10 | 60 |
| Attestation | 10 | 168 |
| Bail | 9 | 26 |
| Bulletin de souscription | 9 | 66 |
| Facture / honoraires | 7 | 465 |
| Feuille de presence | 7 | 18 |
| Fusion / scission | 7 | 155 |
| Modification statutaire | 7 | 57 |
| Annexe / etat | 4 | 4 |
| Contrat de travail | 4 | 8 |
| Lettre de mission | 3 | 118 |
| Audit juridique | 2 | 4 |
| Compromis / vente | 2 | 2 |
| Transmission par succession | 2 | 2 |

## 3. Répartition par forme sociale

| Forme sociale | Modèles |
|---|---:|
| SA | 72 |
| SARL | 70 |
| Forme non precisee | 64 |
| SCI | 40 |
| SARL AU | 30 |
| SNC | 26 |
| SAS | 9 |
| Association | 3 |
| GIE | 2 |

## 4. Champs à remplir

| Champ | Modèles concernés |
|---|---:|
| `{{RAISON_SOCIALE}}` | 291 |
| `{{ADRESSE_SIEGE}}` | 266 |
| `{{NOM_PERSONNE}}` | 258 |
| `{{MONTANT}}` | 240 |
| `{{DATE}}` | 217 |
| `{{NATIONALITE}}` | 90 |
| `{{ADRESSE_PERSONNE}}` | 81 |
| `{{ANNEE}}` | 67 |
| `{{CABINET}}` | 65 |
| `{{CIN}}` | 64 |
| `{{RC}}` | 57 |
| `{{DATE_NAISSANCE}}` | 55 |
| `{{EXERCICE}}` | 34 |
| `{{NUMERO_DEPOT}}` | 32 |
| `{{PASSEPORT}}` | 26 |
| `{{NUMERO_FACTURE}}` | 25 |
| `{{BANQUE}}` | 18 |
| `{{MOIS_ANNEE}}` | 17 |
| `{{PATENTE}}` | 7 |
| `{{RIB}}` | 7 |
| `{{IDENTIFIANT_FISCAL}}` | 6 |
| `{{CNSS}}` | 5 |
| `{{TELEPHONE}}` | 3 |

## 5. Couverture du fonds d'origine

- 8 589 fichiers analysés, 7 393 documents exploitables (le reste étant des fichiers temporaires, des doublons binaires ou des documents vides).
- **5108 documents** (69 %) sont représentés par un modèle.
- Les documents restants sont des pièces uniques ou trop spécifiques pour constituer un modèle réutilisable (courriers ponctuels, pièces de procédure).

## 6. Contrôle qualité

- Recherche automatique des entités du fonds d'origine (noms de sociétés, noms de personnes, cabinets) dans les 316 modèles : **0 modèle(s) en contenant encore** (contrôle du 2026-10-11).
- Champs de remplissage collés à un mot : **0** ; champs dupliqués adjacents : **0** ; années encore écrites en lettres : **0**.
- Contrôle de métadonnées : aucun nom d'auteur ni de société dans les propriétés des fichiers `.docx`.

- Contrôle des données sensibles résiduelles : aucun numéro de téléphone, aucune adresse postale, aucun numéro de compte bancaire ni numéro de carte d'identité ne subsiste dans les modèles.


## 7. Points d'attention

- **Fidélité de mise en page** : les modèles ont été régénérés au format `.docx` avec une mise en page standard (Times New Roman 11, marges de 2 à 2,5 cm). La mise en forme d'origine (tabulations, cadres) n'a pas été reproduite à l'identique.
- **Champs d'adresse** : les marqueurs `{{ADRESSE_SIEGE}}` et `{{ADRESSE_PERSONNE}}` remplacent une adresse complète ; le format attendu est libre.
- **Variantes** : lorsqu'un couple type × forme social conserve plusieurs rédactions distinctes (`__v2`, `__v3`, `__v4`), choisir la variante la plus proche du besoin.
- **Prénoms composés** : dans quelques modèles, un prénom composé du type « Bernard François ANTONY » peut apparaître sous la forme `{{NOM_PERSONNE}} François {{NOM_PERSONNE}}` ; remplacer alors les deux marqueurs par le même nom complet.
- **Formulaires d'origine** : certains documents sources comportaient des blancs à remplir (pointillés) ; ils ont été convertis en champs lorsque le contexte le permettait (`Le {{DATE}} à 15 heures`), sinon conservés tels quels.
- Les documents d'origine (2000-2007) ne sont plus présents dans le dépôt ; ils restent consultables dans l'historique Git si nécessaire.