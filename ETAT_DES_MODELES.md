# État de la base de modèles juridiques

**318 modèles** · issus de la consolidation de **5065 documents** du fonds d'origine (8 589 fichiers, 2000-2007)

## 1. Répartition par famille

| Famille | Modèles | Part |
|---|---:|---:|
| Assemblées générales et conseils (`01_Assemblees_generales`) | 74 | 23 % |
| Constitution et statuts (`02_Constitution_et_statuts`) | 25 | 8 % |
| Capital (`03_Capital`) | 23 | 7 % |
| Cessions et transmissions (`04_Cessions_et_transmissions`) | 12 | 4 % |
| Modifications statutaires (`05_Modifications_statutaires`) | 8 | 3 % |
| Dissolution et fusion (`06_Dissolution_et_fusion`) | 18 | 6 % |
| Formalités (`07_Formalites`) | 31 | 10 % |
| Contrats (`08_Contrats`) | 26 | 8 % |
| Courriers et missions (`09_Courriers_et_missions`) | 41 | 13 % |
| Divers (`10_Divers`) | 60 | 19 % |
| **Total** | **318** | **100 %** |

## 2. Répartition par type de document

| Type de document | Modèles | Documents d'origine représentés |
|---|---:|---:|
| Autre | 23 | 190 |
| Nomination / mandat | 22 | 915 |
| Courrier / lettre | 21 | 288 |
| Statuts | 21 | 67 |
| Convocation | 19 | 387 |
| Proces-verbal AGE | 19 | 274 |
| Depot legal / publicite | 17 | 295 |
| Proces-verbal CA | 16 | 162 |
| Augmentation de capital | 14 | 62 |
| Declaration de conformite | 14 | 273 |
| Proces-verbal AGO | 13 | 378 |
| Procuration / pouvoir | 13 | 321 |
| Dissolution / liquidation | 12 | 186 |
| Contrat de domiciliation | 11 | 114 |
| Acte de cession de parts | 10 | 59 |
| Attestation | 10 | 166 |
| Bail | 9 | 24 |
| Bulletin de souscription | 9 | 60 |
| Modification statutaire | 8 | 59 |
| Facture / honoraires | 7 | 479 |
| Feuille de presence | 7 | 16 |
| Fusion / scission | 6 | 152 |
| Annexe / etat | 4 | 4 |
| Contrat de travail | 4 | 8 |
| Lettre de mission | 3 | 118 |
| Audit juridique | 2 | 4 |
| Compromis / vente | 2 | 2 |
| Transmission par succession | 2 | 2 |

## 3. Répartition par forme sociale

| Forme sociale | Modèles |
|---|---:|
| SA | 73 |
| SARL | 70 |
| Forme non precisee | 66 |
| SCI | 38 |
| SARL AU | 29 |
| SNC | 28 |
| SAS | 9 |
| Association | 3 |
| GIE | 2 |

## 4. Champs à remplir

| Champ | Modèles concernés |
|---|---:|
| `{{RAISON_SOCIALE}}` | 292 |
| `{{NOM_PERSONNE}}` | 268 |
| `{{MONTANT}}` | 247 |
| `{{ADRESSE_SIEGE}}` | 231 |
| `{{DATE}}` | 210 |
| `{{NATIONALITE}}` | 91 |
| `{{ADRESSE_PERSONNE}}` | 85 |
| `{{CIN}}` | 66 |
| `{{CABINET}}` | 64 |
| `{{RC}}` | 58 |
| `{{DATE_NAISSANCE}}` | 54 |
| `{{EXERCICE}}` | 38 |
| `{{ANNEE}}` | 36 |
| `{{NUMERO_DEPOT}}` | 29 |
| `{{NUMERO_FACTURE}}` | 27 |
| `{{PASSEPORT}}` | 23 |
| `{{BANQUE}}` | 18 |
| `{{MOIS_ANNEE}}` | 17 |
| `{{PATENTE}}` | 7 |
| `{{IDENTIFIANT_FISCAL}}` | 6 |
| `{{CNSS}}` | 5 |
| `{{TELEPHONE}}` | 3 |
| `{{RIB}}` | 3 |

## 5. Couverture du fonds d'origine

- 8 589 fichiers analysés, 7 393 documents exploitables (le reste étant des fichiers temporaires, des doublons binaires ou des documents vides).
- **5065 documents** (69 %) sont représentés par un modèle.
- Les documents restants sont des pièces uniques ou trop spécifiques pour constituer un modèle réutilisable (courriers ponctuels, pièces de procédure).

## 6. Contrôle qualité

- **Vérification automatique** : les 318 modèles ont été analysés à la recherche de toute entité issue du lexique du fonds d'origine — **aucune occurrence détectée**.
- Aucun numéro de carte d'identité, de passeport, de registre de commerce, aucune adresse, aucun montant ni aucune date d'origine ne subsiste.
- Les modèles ne contiennent que du texte juridique générique et des champs `{{CHAMP}}`.

## 7. Points d'attention

- **Fidélité de mise en page** : les modèles ont été régénérés au format `.docx` avec une mise en page standard (Times New Roman 11, marges de 2 à 2,5 cm). La mise en forme d'origine (tabulations, cadres) n'a pas été reproduite à l'identique.
- **Champs d'adresse** : les marqueurs `{{ADRESSE_SIEGE}}` et `{{ADRESSE_PERSONNE}}` remplacent une adresse complète ; le format attendu est libre.
- **Variantes** : lorsqu'un couple type × forme social conserve plusieurs rédactions distinctes (`__v2`, `__v3`, `__v4`), choisir la variante la plus proche du besoin.
- Les documents d'origine (2000-2007) ne sont plus présents dans le dépôt ; ils restent consultables dans l'historique Git si nécessaire.