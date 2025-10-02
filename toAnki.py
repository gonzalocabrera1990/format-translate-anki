import genanki

# Definir el modelo de tarjeta
my_model = genanki.Model(
    1607392319,
    'Modelo Phrasal Verbs',
    fields=[
        {'name': 'Phrasal Verb'},
        {'name': 'Significado'},
    ],
    templates=[
        {
            'name': 'Tarjeta',
            'qfmt': '{{Phrasal Verb}}',   # Lo que aparece en la pregunta
            'afmt': '{{FrontSide}}<hr id="answer">{{Significado}}',  # Respuesta
        },
    ])

# Crear la baraja
my_deck = genanki.Deck(
    2059400110,
    'Phrasal Verbs con Anki + AI'
)

# Leer archivo de texto y agregar notas
with open("files/info.txt", "r", encoding="utf-8") as f:
    for line in f:
        if "-" in line:
            phrasal, meaning = line.strip().split("-", 1)
            note = genanki.Note(
                model=my_model,
                fields=[phrasal.strip(), meaning.strip()]
            )
            my_deck.add_note(note)

# Exportar a archivo .apkg
genanki.Package(my_deck).write_to_file("phrasal_verbs.apkg")

print("✅ Archivo 'phrasal_verbs.apkg' generado con éxito.")
