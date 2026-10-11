# État de la base de modèles juridiques

**139 modèles** · issus de la consolidation de **3245 documents** du fonds d'origine (8 589 fichiers, 2000-2007)

## 1. Répartition par famille

| Famille | Modèles | Part |
|---|---:|---:|
| Assemblées générales et conseils (`01_Assemblees_generales`) | 28 | 20 % |
| Constitution et statuts (`02_Constitution_et_statuts`) | 11 | 8 % |
| Capital (`03_Capital`) | 8 | 6 % |
| Cessions et transmissions (`04_Cessions_et_transmissions`) | 7 | 5 % |
| Modifications statutaires (`05_Modifications_statutaires`) | 4 | 3 % |
| Dissolution et fusion (`06_Dissolution_et_fusion`) | 11 | 8 % |
| Formalités (`07_Formalites`) | 12 | 9 % |
| Contrats (`08_Contrats`) | 16 | 12 % |
| Courriers et missions (`09_Courriers_et_missions`) | 18 | 13 % |
| Divers (`10_Divers`) | 24 | 17 % |
| **Total** | **139** | **100 %** |

## 2. Répartition par type de document

| Type de document | Modèles | Documents d'origine représentés |
|---|---:|---:|
| Autre | 8 | 129 |
| Nomination / mandat | 8 | 624 |
| Statuts | 7 | 117 |
| Contrat de domiciliation | 6 | 86 |
| Convocation | 6 | 126 |
| Courrier / lettre | 6 | 199 |
| Declaration de conformite | 6 | 163 |
| Depot legal / publicite | 6 | 188 |
| Dissolution / liquidation | 6 | 169 |
| Proces-verbal AGE | 6 | 156 |
| Proces-verbal AGO | 6 | 204 |
| Proces-verbal CA | 6 | 59 |
| Procuration / pouvoir | 6 | 171 |
| Acte de cession de parts | 5 | 40 |
| Attestation | 5 | 153 |
| Augmentation de capital | 5 | 32 |
| Fusion / scission | 5 | 151 |
| Annexe / etat | 4 | 4 |
| Bail | 4 | 11 |
| Contrat de travail | 4 | 8 |
| Facture / honoraires | 4 | 243 |
| Feuille de presence | 4 | 9 |
| Modification statutaire | 4 | 51 |
| Bulletin de souscription | 3 | 26 |
| Lettre de mission | 3 | 118 |
| Audit juridique | 2 | 4 |
| Compromis / vente | 2 | 2 |
| Transmission par succession | 2 | 2 |

## 3. Répartition par forme sociale

| Forme sociale | Modèles |
|---|---:|
| Forme non precisee | 25 |
| SA | 25 |
| SARL | 24 |
| SCI | 20 |
| SARL AU | 17 |
| SNC | 15 |
| SAS | 8 |
| Association | 3 |
| GIE | 2 |

## 4. Champs à remplir

| Champ | Modèles concernés |
|---|---:|
| `{{RAISON_SOCIALE}}` | 128 |
| `{{ADRESSE_SIEGE}}` | 117 |
| `{{NOM_PERSONNE}}` | 114 |
| `{{MONTANT}}` | 103 |
| `{{DATE}}` | 92 |
| `{{NATIONALITE}}` | 41 |
| `{{ADRESSE_PERSONNE}}` | 39 |
| `{{CABINET}}` | 34 |
| `{{ANNEE}}` | 31 |
| `{{RC}}` | 30 |
| `{{CIN}}` | 29 |
| `{{DATE_NAISSANCE}}` | 24 |
| `{{NUMERO_DEPOT}}` | 13 |
| `{{EXERCICE}}` | 12 |
| `{{NUMERO_FACTURE}}` | 11 |
| `{{PASSEPORT}}` | 10 |
| `{{MOIS_ANNEE}}` | 9 |
| `{{PATENTE}}` | 6 |
| `{{BANQUE}}` | 6 |
| `{{IDENTIFIANT_FISCAL}}` | 5 |
| `{{CNSS}}` | 4 |
| `{{RIB}}` | 3 |
| `{{TELEPHONE}}` | 2 |

## 5. Couverture du fonds d'origine

- 8 589 fichiers analysés, 7 393 documents exploitables (le reste étant des fichiers temporaires, des doublons binaires ou des documents vides).
- **3245 documents** (44 %) sont représentés par un modèle.
- Les documents restants sont des pièces uniques ou trop spécifiques pour constituer un modèle réutilisable (courriers ponctuels, pièces de procédure).

## 6. Contrôle qualité

- Recherche automatique des entités du fonds d'origine (noms de sociétés, noms de personnes, cabinets) dans les 139 modèles : **0 modèle(s) en contenant encore** (contrôle du 2026-10-11).
- Champs de remplissage collés à un mot : **0** ; champs dupliqués adjacents : **0** ; années encore écrites en lettres : **0**.
- Contrôle de métadonnées : aucun nom d'auteur ni de société dans les propriétés des fichiers `.docx`.

- Contrôle des données sensibles résiduelles : aucun numéro de téléphone, aucune adresse postale, aucun numéro de compte bancaire ni numéro de carte d'identité ne subsiste dans les modèles.


## 7. Points d'attention

- **Fidélité de mise en page** : les modèles ont été régénérés au format `.docx` avec une mise en page standard (Times New Roman 11, marges de 2 à 2,5 cm). La mise en forme d'origine (tabulations, cadres) n'a pas été reproduite à l'identique.
- **Champs d'adresse** : les marqueurs `{{ADRESSE_SIEGE}}` et `{{ADRESSE_PERSONNE}}` remplacent une adresse complète ; le format attendu est libre.
- **Un seul modèle par type × forme** : les rédactions alternatives utilisées par d'autres sociétés du fonds ont été écartées ; le modèle conservé est le plus représentatif (celui utilisé par le plus grand nombre de dossiers).
- **Prénoms composés** : dans quelques modèles, un prénom composé peut apparaître sous la forme `{{NOM_PERSONNE}} Jean {{NOM_PERSONNE}}` ; remplacer alors les deux marqueurs par le même nom complet.
- **Formulaires d'origine** : certains documents sources comportaient des blancs à remplir (pointillés) ; ils ont été convertis en champs lorsque le contexte le permettait (`Le {{DATE}} à 15 heures`), sinon conservés tels quels.
- Les documents d'origine (2000-2007) ne sont plus présents dans le dépôt ; ils restent consultables dans l'historique Git si nécessaire.