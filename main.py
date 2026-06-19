import customtkinter

from gif_player import GifPlayer
from text_animator import show_text_letter_by_letter, show_text_word_by_word

WORD_DELAY = 75
LETTER_DELAY = 20
FONT_SIZE = 18
WORD_TEXT = "This is a short example sentence that appears word by word."
LETTER_TEXT = "This is an example sentence that slowly appears letter by letter when you press the button."


app = customtkinter.CTk()
app.geometry("1000x660")

app.grid_rowconfigure(1, weight=1)
app.grid_columnconfigure(0, weight=3)
app.grid_columnconfigure(1, weight=1)

content_frame = customtkinter.CTkFrame(app)
content_frame.grid(row=1, column=0, sticky="nsew")

content_frame.grid_rowconfigure(0, weight=1)
content_frame.grid_columnconfigure(0, weight=3)
content_frame.grid_columnconfigure(1, weight=1)

controls_frame = customtkinter.CTkFrame(app)
controls_frame.grid(row=0, column=0, columnspan=2, sticky="ew", padx=10, pady=10)

left_container = customtkinter.CTkFrame(content_frame)
left_container.grid(row=0, column=0, sticky="nsew", padx=(20, 10), pady=20)

prompt_label = customtkinter.CTkLabel(left_container, text="Prompt", font=customtkinter.CTkFont(size=14, weight="bold"))
prompt_label.pack(padx=20, pady=(0, 2), anchor="nw")

prompt_textbox = customtkinter.CTkTextbox(left_container, width=250, height=80, font=customtkinter.CTkFont(size=FONT_SIZE), wrap="word")
prompt_textbox.pack(fill="x", expand=False, padx=20, pady=(0, 10))

answer_label = customtkinter.CTkLabel(left_container, text="Answer", font=customtkinter.CTkFont(size=14, weight="bold"))
answer_label.pack(padx=20, pady=(10, 2), anchor="nw")

textbox = customtkinter.CTkTextbox(left_container, width=250, height=80, font=customtkinter.CTkFont(size=FONT_SIZE), wrap="word")
textbox.pack(fill="both", expand=True, padx=20, pady=(20, 20))

right_container = customtkinter.CTkFrame(content_frame)
right_container.grid(row=0, column=1, sticky="nsew", padx=(10, 20), pady=20)

right_container.grid_rowconfigure(0, weight=1)
right_container.grid_columnconfigure(0, weight=1)

sidebar_panel = customtkinter.CTkFrame(app, width=250)
sidebar_panel.grid(row=1, column=1, sticky="nsew", padx=(0, 10), pady=10)
sidebar_panel.grid_propagate(False)

sidebar_title = customtkinter.CTkLabel(
    sidebar_panel,
    text="Info Panel",
    font=customtkinter.CTkFont(size=16, weight="bold"),
)
sidebar_title.pack(anchor="nw", padx=16, pady=(16, 8))

sidebar_body = customtkinter.CTkLabel(
    sidebar_panel,
    text="This panel is reserved for extra info or content.",
    justify="left",
    wraplength=210,
)
sidebar_body.pack(anchor="nw", padx=16, pady=(0, 16))

gif_player = GifPlayer(right_container, initial_gif_name="Peter.gif")


def switch_gif(gif_name):
    gif_player.set_active_gif(gif_name)


def word_button_callback():
    gif_player.play_gif()
    show_text_word_by_word(app, textbox, gif_player.stop_gif, WORD_TEXT, WORD_DELAY)


def letter_button_callback():
    gif_player.play_gif()
    show_text_letter_by_letter(app, textbox, gif_player.stop_gif, LETTER_TEXT, LETTER_DELAY)


button_word = customtkinter.CTkButton(
    controls_frame,
    text="Write word by word",
    command=word_button_callback,
)
button_word.grid(row=0, column=0, padx=(0, 10), pady=10, sticky="w")

button_letter = customtkinter.CTkButton(
    controls_frame,
    text="Write letter by letter",
    command=letter_button_callback,
)
button_letter.grid(row=0, column=1, pady=10, sticky="w")

button_normal = customtkinter.CTkButton(
    controls_frame,
    text="Normal",
    command=lambda: switch_gif("Peter.gif"),
)
button_normal.grid(row=0, column=2, padx=(10, 0), pady=10, sticky="w")

button_happy = customtkinter.CTkButton(
    controls_frame,
    text="Happy",
    command=lambda: switch_gif("Happy.gif"),
)
button_happy.grid(row=0, column=3, padx=(10, 0), pady=10, sticky="w")

button_angry = customtkinter.CTkButton(
    controls_frame,
    text="Angry",
    command=lambda: switch_gif("Angry.gif"),
)
button_angry.grid(row=0, column=4, padx=(10, 0), pady=10, sticky="w")


if __name__ == "__main__":
    app.mainloop()
