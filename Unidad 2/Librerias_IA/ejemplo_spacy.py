import pandas as pd
import spacy

nlp = spacy.load("es_core_news_sm")

df = pd.read_csv("estudiantes_spacy.csv")

# analiza cada comentario
for i, fila in df.iterrows():
    comentario = fila["comentario"]
    
    doc = nlp(comentario)
    
    print(f"\nEstudiante: {fila['nombre']}")
    print("Comentario:", comentario)
    print("Entidades detectadas:")

    for ent in doc.ents:
        print(ent.text, "-", ent.label_)