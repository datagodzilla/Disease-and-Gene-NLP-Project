# Building Local Biomedical Entity Databases for Solr

This guide documents the process for downloading, processing, and indexing biomedical entity databases (disease, gene, chemical, drug) for use with Solr in the bio-ner package.

## Overview
You will:
1. Download raw data from public biomedical sources
2. Parse and clean the data
3. Create Solr schema files
4. Import processed data into Solr collections

## Sources and References
- Diseases: UMLS, MeSH, ICD-10
- Genes: NCBI Gene, UniProt
- Chemicals/Drugs: PubChem, ChEBI, DrugBank, MeSH

## Step-by-Step Instructions


### 1. Download Data

#### Disease Databases
- **UMLS Metathesaurus**: https://www.nlm.nih.gov/research/umls/licensedcontent/umlsknowledgesources.html (Requires free UMLS account and license agreement)
- **MeSH**: https://www.nlm.nih.gov/databases/download/mesh.html (No registration required)
- **ICD-10**: https://www.who.int/standards/classifications/classification-of-diseases (Requires registration)

#### Gene Databases
- **NCBI Gene**: https://ftp.ncbi.nlm.nih.gov/gene/DATA/ (No registration required)
- **UniProt**: https://www.uniprot.org/downloads (No registration required)

#### Drug Databases
- **DrugBank**: https://go.drugbank.com/releases/latest (Requires free academic registration)
- **MeSH (Drugs)**: https://www.nlm.nih.gov/databases/download/mesh.html (No registration required)

#### Chemical Databases
- **PubChem**: https://ftp.ncbi.nlm.nih.gov/pubchem/ (No registration required)
- **ChEBI**: https://ftp.ebi.ac.uk/pub/databases/chebi/ (No registration required)

---

### 2. Parse and Clean Data
- Example scripts or tools for extracting relevant fields
- Tips for handling large files

### 3. Create Solr Schemas
- Example schema.xml for each entity type
- How to use provided scripts (e.g., create_schemas.sh)

### 4. Import Data into Solr
- Using Solr’s data import tools
- Example commands for loading data

---

## Detailed Steps (to be filled as you proceed)

