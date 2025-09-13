import streamlit as st
import pandas as pd
from bionlp.processors import DiseaseProcessor, GeneProcessor, ChemicalProcessor
# Add DrugProcessor import if available

st.title('BioNER: Disease, Gene, Drug, Chemical Entity Recognition')

uploaded_file = st.file_uploader('Upload input.xlsx', type=['xlsx'])
if uploaded_file:
    df = pd.read_excel(uploaded_file)
    st.write('Input Data:', df)
    disease_ner = DiseaseProcessor('disease-model')
    gene_ner = GeneProcessor('gene-model')
    chemical_ner = ChemicalProcessor('chemical-model')
    # drug_ner = DrugProcessor('drug-model') # Uncomment if DrugProcessor exists
    results = []
    for idx, row in df.iterrows():
        text = row['text']
        disease_entities = disease_ner.normalize_disease_entities([text])
        gene_entities = gene_ner.normalize_genetic_entities([text])
        chemical_entities = chemical_ner.normalize_chemical_entities([text])
        # drug_entities = drug_ner.normalize_drug_entities([text]) # Uncomment if DrugProcessor exists
        all_entities = disease_entities + gene_entities + chemical_entities # + drug_entities
        visualization = text
        for ent in all_entities:
            visualization = visualization.replace(ent.get('text_term',''), f"[{{ent.get('text_term','')}}]")
        results.append({
            'text': text,
            'visualization': visualization,
            'disease_entities': ', '.join([e.get('text_term','') for e in disease_entities]),
            'gene_entities': ', '.join([e.get('text_term','') for e in gene_entities]),
            'chemical_entities': ', '.join([e.get('text_term','') for e in chemical_entities]),
            # 'drug_entities': ', '.join([e.get('text_term','') for e in drug_entities]), # Uncomment if DrugProcessor exists
        })
    out_df = pd.DataFrame(results)
    st.write('NER Results:', out_df)
    st.download_button('Download output.xlsx', out_df.to_excel(index=False), file_name='output.xlsx')
