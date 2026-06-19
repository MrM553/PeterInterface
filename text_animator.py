def _animate_text(app, textbox, stop_callback, text, delay_ms, items):
    textbox.delete("1.0", "end")

    def insert_item(index):
        if index < len(items):
            textbox.insert("end", items[index])
            textbox.see("end")
            app.after(delay_ms, lambda: insert_item(index + 1))
        else:
            stop_callback()

    insert_item(0)


def show_text_word_by_word(app, textbox, stop_callback, text, delay_ms=75):
    words = text.split()
    items = [word + (" " if i < len(words) - 1 else "\n") for i, word in enumerate(words)]
    _animate_text(app, textbox, stop_callback, text, delay_ms, items)


def show_text_letter_by_letter(app, textbox, stop_callback, text, delay_ms=20):
    items = list(text) + ["\n"]
    _animate_text(app, textbox, stop_callback, text, delay_ms, items)
