
import pandas as pd
from bionlp.processors import DiseaseProcessor, GeneProcessor, ChemicalProcessor
# Add DrugProcessor import if available
from spacy import displacy

DISEASE_MODEL = 'disease-model'
GENE_MODEL = 'gene-model'
CHEMICAL_MODEL = 'chemical-model'
# DRUG_MODEL = 'drug-model' # Uncomment if DrugProcessor exists

ENTITY_COLORS = {
    'DISEASE': 'orange',
    'GENE': 'red',
    'DRUG': 'green',
    'CHEMICAL': 'blue'
}

def displacy_visualization(text, entities):
    ents = []
    for ent in entities:
        ents.append({
            'start': text.find(ent.get('text_term','')),
            'end': text.find(ent.get('text_term','')) + len(ent.get('text_term','')),
            'label': ent.get('type','UNKNOWN')
        })
    doc = {'text': text, 'ents': ents, 'title': None}
    options = {'colors': ENTITY_COLORS}
    html = displacy.render(doc, style='ent', manual=True, options=options)
    return html

def main():
    df = pd.read_excel('input.xlsx')
    if 'text' not in df.columns:
        raise ValueError('input.xlsx must have a "text" column')
    disease_ner = DiseaseProcessor(DISEASE_MODEL)
    gene_ner = GeneProcessor(GENE_MODEL)
    chemical_ner = ChemicalProcessor(CHEMICAL_MODEL)
    # drug_ner = DrugProcessor(DRUG_MODEL) # Uncomment if DrugProcessor exists
    results = []
    for idx, row in df.iterrows():
        text = row['text']
        disease_entities = disease_ner.normalize_disease_entities([text])
        gene_entities = gene_ner.normalize_genetic_entities([text])
        chemical_entities = chemical_ner.normalize_chemical_entities([text])
        # drug_entities = drug_ner.normalize_drug_entities([text]) # Uncomment if DrugProcessor exists
        all_entities = []
        for ent in disease_entities:
            ent['type'] = 'DISEASE'
        for ent in gene_entities:
            ent['type'] = 'GENE'
        for ent in chemical_entities:
            ent['type'] = 'CHEMICAL'
        # for ent in drug_entities:
        #     ent['type'] = 'DRUG'
        all_entities = disease_entities + gene_entities + chemical_entities # + drug_entities
        visualization = displacy_visualization(text, all_entities)
        for ent in all_entities:
            results.append({
                'text': text,
                'entity': ent.get('text_term', ''),
                'entity_type': ent.get('type', 'UNKNOWN'),
                'confidence': ent.get('score', ''),
                'visualization': visualization,
                'disease_entities': ', '.join([e.get('text_term','') for e in disease_entities]),
                'gene_entities': ', '.join([e.get('text_term','') for e in gene_entities]),
                'chemical_entities': ', '.join([e.get('text_term','') for e in chemical_entities]),
                # 'drug_entities': ', '.join([e.get('text_term','') for e in drug_entities]), # Uncomment if DrugProcessor exists
            })
    out_df = pd.DataFrame(results)
    out_df.to_excel('output.xlsx', index=False)

if __name__ == '__main__':
    main()
