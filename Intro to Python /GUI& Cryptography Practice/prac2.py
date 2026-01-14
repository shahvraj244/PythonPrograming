from nicegui import ui

# -------- generate a key -----------------

def generate_key(text: str) -> int:
    h = 0x9E3779B1
    for x in text:
        h = h * ord(x)
        h = h * 0x517CC1C7
        h = h & 0xFFFFFFFF
    h = h ^ len(text)
    return h

# ---- UI -----

with ui.card().style("padding: 30px; width: 400px; text-align: left"):
    ui.label("Hashing").style("color:green; font-size: 36px; font-weight: bold;")

    input_field = ui.input(label="").props('outlined').style(
        "font-size: 30px; width: 100%;"
    )

    result_label = ui.label("").style(
        "font-family: sans-serif; font-size: 30px; margin-top: 20px;"
    )

    def hash_now():
        text = input_field.value or ""
        if text.strip() == "":
            result_label.text = ""
            result_label.update()
        else:
            hash_value = generate_key(text)
            result_label.text = f"Hash value: {hash_value}"
            result_label.style(
                "font-family: sans-serif; font-size: 30px; background-color: yellow; "
                "padding: 5px; border-radius: 6px;"
            )
            result_label.update()

    ui.button("GET HASH", color="blue", on_click=hash_now).style("margin-top: 15px;")

ui.run(title="Hashing", port=3660)
