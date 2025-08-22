from tkinter import *
from tkinter import messagebox
from googletrans import Translator
from iso639 import Lang


class Program:

    def __init__(self):
        self.from_lang = None
        self.languages_list = None
        self.window = Tk()
        self.wanted_langs = []
        self.from_lang_text = None

    def DO_THE_PROCESS(self):
        self.ask_for_langs()

    def ask_for_langs(self):
        self.window.minsize(height=375, width=700)
        self.window.maxsize(height=375, width=700)

        self.window.config(bg="#ED2B2A")

        self.window.title("Youtube Translator")
        greetings = Label(text="Welcome to the Youtube Translator Service!", font=("Arial", 16, "bold"),
                          bg="#ED2B2A", fg="White")
        greetings.place(x=140, y=40)

        def radio_used():
            if radio_state.get() == 1:
                self.from_lang = "English"
            else:
                self.from_lang = "Arabic"
            self.clean_up()
            self.get_all_lang_file()
            self.user_choose_langs()

        from_lang_label = Label(text="What's the language that you want to translate from?",
                                font=("Arial", 10, "normal"),
                                bg="#ED2B2A", fg="White")
        from_lang_label.place(x=200, y=80)
        radio_state = IntVar()
        button1 = Radiobutton(text="English", value=1,
                              variable=radio_state, command=radio_used, bg="#116D6E", fg="White")
        button2 = Radiobutton(text="Arabic", value=2,
                              variable=radio_state, command=radio_used, bg="#116D6E", fg="White")
        button1.place(x=160, y=140)
        button2.place(x=480, y=140)

        self.window.mainloop()

    def get_all_lang_file(self):

        with open(file="all_languages.txt", mode="r") as languages_file:
            self.languages_list = [lang.strip("\n") for lang in languages_file.readlines()]
            if self.from_lang == "English":
                self.languages_list.insert(8, "Arabic")
            else:
                self.languages_list.insert(8, "English")

    def clean_up(self):
        for widget in self.window.winfo_children():
            widget.destroy()

    def user_choose_langs(self):

        choose_langs_label = Label(text="Choose the languages you want to translate to:", font=("Arial", 12, "bold"),
                                   bg="#ED2B2A")

        def button1_clicked():
            lang_name = button1.cget("text")
            self.wanted_langs.append(lang_name)

        def button2_clicked():
            lang_name = button2.cget("text")
            self.wanted_langs.append(lang_name)

        def button3_clicked():
            lang_name = button3.cget("text")
            self.wanted_langs.append(lang_name)

        def button4_clicked():
            lang_name = button4.cget("text")
            self.wanted_langs.append(lang_name)

        def button5_clicked():
            lang_name = button5.cget("text")
            self.wanted_langs.append(lang_name)

        def button6_clicked():
            lang_name = button6.cget("text")
            self.wanted_langs.append(lang_name)

        def button7_clicked():
            lang_name = button7.cget("text")
            self.wanted_langs.append(lang_name)

        def button8_clicked():
            lang_name = button8.cget("text")
            self.wanted_langs.append(lang_name)

        def button9_clicked():
            lang_name = button9.cget("text")
            self.wanted_langs.append(lang_name)

        def button10_clicked():
            lang_name = button10.cget("text")
            self.wanted_langs.append(lang_name)

        def button11_clicked():
            lang_name = button11.cget("text")
            self.wanted_langs.append(lang_name)

        def button12_clicked():
            lang_name = button12.cget("text")
            self.wanted_langs.append(lang_name)

        def button13_clicked():
            lang_name = button13.cget("text")
            self.wanted_langs.append(lang_name)

        def button14_clicked():
            lang_name = button14.cget("text")
            self.wanted_langs.append(lang_name)

        def button15_clicked():
            lang_name = button15.cget("text")
            self.wanted_langs.append(lang_name)

        def custom_language_clicked():
            lang_name = custom_language.cget("text")
            self.wanted_langs.append(lang_name)

        def all_languages_clicked():
            for lang_name in self.languages_list:
                self.wanted_langs.append(lang_name)

        def all_right_clicked():
            all_right_langs = [f"{custom_language.cget('text')}", "French", "German", "Indonesian", "Italian", "Spanish", "Swedish", "Turkish"]
            for lang_name in all_right_langs:
                self.wanted_langs.append(lang_name)

        def clear_clicked():
            self.wanted_langs = []

        def submit_clicked():
            self.clean_wanted_langs()
            if len(self.wanted_langs) == 0:
                messagebox.showerror(title="No Languages Selected",
                                     message="Please choose the languages that you want to translate to")
            else:
                answer = messagebox.askokcancel(title="Languages Selected",
                                                message="These are the selected languages:\n"
                                                        f"{self.wanted_langs}")
                if answer:
                    self.clean_up()
                    self.ask_user_for_text_2_translate()
                else:
                    self.wanted_langs = []

        button1 = Button(text=f"{self.languages_list[0]}", command=button1_clicked, bg="#BAD7E9", fg="Black")
        button2 = Button(text=f"{self.languages_list[1]}", command=button2_clicked, bg="#BAD7E9", fg="Black")
        button3 = Button(text=f"{self.languages_list[2]}", command=button3_clicked, bg="#BAD7E9", fg="Black")
        button4 = Button(text=f"{self.languages_list[3]}", command=button4_clicked, bg="#BAD7E9", fg="Black")
        button5 = Button(text=f"{self.languages_list[4]}", command=button5_clicked, bg="#BAD7E9", fg="Black")
        button6 = Button(text=f"{self.languages_list[5]}", command=button6_clicked, bg="#BAD7E9", fg="Black")
        button7 = Button(text=f"{self.languages_list[6]}", command=button7_clicked, bg="#BAD7E9", fg="Black")
        button8 = Button(text=f"{self.languages_list[7]}", command=button8_clicked, bg="#BAD7E9", fg="Black")
        button9 = Button(text=f"{self.languages_list[9]}", command=button9_clicked, bg="#BAD7E9", fg="Black")
        button10 = Button(text=f"{self.languages_list[10]}", command=button10_clicked, bg="#BAD7E9", fg="Black")
        button11 = Button(text=f"{self.languages_list[11]}", command=button11_clicked, bg="#BAD7E9", fg="Black")
        button12 = Button(text=f"{self.languages_list[12]}", command=button12_clicked, bg="#BAD7E9", fg="Black")
        button13 = Button(text=f"{self.languages_list[13]}", command=button13_clicked, bg="#BAD7E9", fg="Black")
        button14 = Button(text=f"{self.languages_list[14]}", command=button14_clicked, bg="#BAD7E9", fg="Black")
        button15 = Button(text=f"{self.languages_list[15]}", command=button15_clicked, bg="#BAD7E9", fg="Black")
        custom_language = Button(text=f"{self.languages_list[8]}", command=custom_language_clicked, bg="#BAD7E9",
                                 fg="Black")
        all_languages = Button(text="All Languages", command=all_languages_clicked, bg="#4269b9", fg="White")
        all_right = Button(text="All Right\nLanguages -->", command=all_right_clicked, bg="#4269b9", fg="White")
        clear = Button(text="CLEAR", command=clear_clicked, bg="#DA1212")
        submit = Button(text="SUBMIT", command=submit_clicked, bg="#5D9C59", fg="Black")

        choose_langs_label.place(x=0, y=0)
        all_languages.place(x=307.5, y=40)
        all_right.place(x=307.5, y=80)
        clear.place(x=655, y=350)
        submit.place(x=307.5, y=280, width=85)
        button1.place(x=120, y=40, width=80)
        button2.place(x=120, y=80, width=80)
        button3.place(x=120, y=120, width=80)
        button4.place(x=120, y=160, width=80)
        button5.place(x=120, y=200, width=80)
        button6.place(x=120, y=240, width=80)
        button7.place(x=120, y=280, width=80)
        button8.place(x=120, y=320, width=80)
        custom_language.place(x=500, y=40, width=80)
        button9.place(x=500, y=80, width=80)
        button10.place(x=500, y=120, width=80)
        button11.place(x=500, y=160, width=80)
        button12.place(x=500, y=200, width=80)
        button13.place(x=500, y=240, width=80)
        button14.place(x=500, y=280, width=80)
        button15.place(x=500, y=320, width=80)

    def clean_wanted_langs(self):
        for lang in self.wanted_langs:
            if self.wanted_langs.count(lang) > 1:
                for _ in range(self.wanted_langs.count(lang) - 1):
                    self.wanted_langs.remove(lang)

    def ask_user_for_text_2_translate(self):
        def submit_input():
            textbox_text = textbox.get("1.0", END)
            if textbox_text.strip() == "Insert your text here." or textbox_text.strip() == "":
                messagebox.showerror(title="Error", message="Please Insert a valid text.")
            else:
                translator = Translator()
                if self.manual_detect_lang(text=textbox_text) == self.from_lang:
                    self.from_lang_text = textbox.get("1.0", END).strip()
                    messagebox.showinfo(title="Success",
                                        message="Text submitted successfully!\nThe translation will be available soon.")
                    self.window.quit()
                else:
                    messagebox.showerror(title="Error",
                                         message=f"The language that you inserted seems to not be {self.from_lang},"
                                                 " please insert text with the same language you chose."
                                                 "If you did, please retry submitting")

        label = Label(text="Please insert the text that you want to translate...",
                      bg="#ED2B2A", fg="White", font=("Arial", 12, "bold"))
        from_lang_label = Label(text=f"Translating from {self.from_lang}",
                                bg="#ED2B2A", fg="White", font=("Arial", 10, "normal"))
        textbox = Text(height=5, width=30)
        textbox.focus()
        textbox.insert(END, "Insert your text here.")
        submit_input_button = Button(text="Submit", command=submit_input, bg="#5D9C59", fg="Black")

        label.place(x=0, y=0)
        from_lang_label.place(x=0, y=30)
        textbox.place(x=250, y=100)
        submit_input_button.place(x=500, y=240)

    @staticmethod
    def manual_detect_lang(text):
        alphabets = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s",
                     "t", "u", "v", "w", "x", "y", "z"]
        for char in alphabets:
            if char in text:
                return "English"
        return "Arabic"
