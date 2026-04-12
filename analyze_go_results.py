# GO Analysis Summary Script
import pandas as pd
import matplotlib.pyplot as plt

# Load GO annotations
go_df = pd.read_csv('gene_ontology_annotations.csv')
print(f"Loaded {len(go_df)} gene annotations")

# Top processes
enriched_df = pd.read_csv('enriched_go_terms.csv')
print("\nTop GO Terms:")
print(enriched_df.head(10))
