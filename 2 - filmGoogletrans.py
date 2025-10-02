# Translate the sentences after "-"
import asyncio
from googletrans import Translator

async def translate_text():
     async with Translator() as translator:
        with open("file_name_input","r",encoding="utf-8") as f, open("file_name_output","w",encoding="utf-8") as out:
            for line in f:
                line=line.strip()
                if not line or " - " not in line:
                    continue
                pelicula, frase = line.split(" - ",1)
                try:
                    texto = await translator.translate(frase, src="en", dest="es")
                    txt = texto.text
                except Exception as e:
                    txt = "(ERROR_TRADUCCIÓN)"
                out.write(f"{pelicula} - {frase} - {txt}\n")
asyncio.run(translate_text())
print("✅ Success translation.")