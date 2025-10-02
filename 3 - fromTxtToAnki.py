# a_apkg.py
import genanki

input_file = " " #set de input file.txt
output_apkg = " " #set de output file.txt

my_model = genanki.Model(
    1607392321,
    'Modelo Frases Películas',
    fields=[
        {'name': 'Pelicula'},
        {'name': 'Ingles'},
        {'name': 'Español'},
    ],
    templates=[
        {
            'name': 'Card 1',
            'qfmt': '<i>({{Pelicula}})</i><br><b>{{Ingles}}</b>',
            'afmt': '{{FrontSide}}<hr id="answer">{{Español}}',
        }
    ])

# Vreat deck
my_deck = genanki.Deck(
    2059400113,
    'Frases de Películas - All (EN↔ES)'
)

# Read and create note
with open(input_file, "r", encoding="utf-8") as f:
    for linea in f:
        partes = linea.strip().split(" - ")
        if len(partes) == 3:
            pelicula, frase_en, frase_es = partes
            note = genanki.Note(
                model=my_model,
                fields=[pelicula, frase_en, frase_es]
            )
            my_deck.add_note(note)

# Export to APKG
genanki.Package(my_deck).write_to_file(output_apkg)

print(f"✅ Archivo '{output_apkg}' generado con éxito. ¡Listo para importar en Anki!")
