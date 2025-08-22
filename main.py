from googletrans import Translator
from iso639 import Lang
from operations import Program
import time
import os
import pathlib

program = Program()
program.DO_THE_PROCESS()

wanted_langs = program.wanted_langs
src_lang_text = program.from_lang_text
src_lang = program.from_lang
text_translated_completion = f"{src_lang}\n{src_lang_text}\n\n" \
                             f"-------------------------------------------------------------\n"


wanted_langs_code = []
for lang in wanted_langs:
    lg = Lang(lang)
    wanted_langs_code.append(lg.pt1)

translator = Translator()
text_from_ar_2_en = None
if src_lang == "Arabic":
    translation = translator.translate(text=src_lang_text, dest=Lang("English").pt1, src=Lang("Arabic").pt1)
    text_from_ar_2_en = translation.text

percentage = round(100 / len(wanted_langs), 2)
percentage_increment = percentage


print("------- 0% -------\n")
for index in range(len(wanted_langs)):
    lang = wanted_langs[index]
    lang_code = wanted_langs_code[index]
    if lang_code == "zh" and src_lang != "Arabic" and lang != "English":
        translation = translator.translate(text=src_lang_text, dest=f"{lang_code}-cn", src=Lang(src_lang).pt1)
        text_translated_completion += f"\n{lang}\n  {translation.text}\n"

        translation = translator.translate(text=src_lang_text, dest=f"{lang_code}-tw", src=Lang(src_lang).pt1)
        text_translated_completion += f"\n{lang}\n  {translation.text}\n"
    else:
        if src_lang == "Arabic":
            if lang_code == "zh":
                translation = translator.translate(text=text_from_ar_2_en, dest=f"{lang_code}-cn",
                                                   src=Lang("English").pt1)
                text_translated_completion += f"\n{lang}\n  {translation.text}\n"

                translation = translator.translate(text=text_from_ar_2_en, dest=f"{lang_code}-tw",
                                                   src=Lang("English").pt1)
                text_translated_completion += f"\n{lang}\n  {translation.text}\n"

            elif lang == "English":
                text_translated_completion += f"\nEnglish\n {text_from_ar_2_en}\n"
                time.sleep(1)
            else:
                translation = translator.translate(text=text_from_ar_2_en, dest=f"{lang_code}", src=Lang("English").pt1)
                text_translated_completion += f"\n{lang}\n  {translation.text}\n"
        else:
            translation = translator.translate(text=src_lang_text, dest=lang_code, src=Lang(src_lang).pt1)
            text_translated_completion += f"\n{lang}\n  {translation.text}\n"

    if percentage + percentage_increment > 100:
        print("------- 100% -------\n")
        print("------- Translation Completed! -------")
    else:
        print(f"------- {percentage}% -------\n")
        percentage += percentage_increment


script_directory = pathlib.Path(__file__).resolve().parent
file_path = script_directory / "after_translation" / "translated_file.txt"

with open(file=file_path, mode="w", encoding="utf-8") as file:
    file.write(text_translated_completion)

os.startfile(file_path)
