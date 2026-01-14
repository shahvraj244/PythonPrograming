from nicegui import ui

ui.label("Welcome to NiceGUI!").style("color: purple; font-size: 40px")

# ------------------- GREETING ------------------------
def greet():
    name = input_field.value.strip()
    msg = f"Hello, {name}"  
    ui.notify(msg)

# ------------------- COUNTER ------------------------
class State:
    count = 0

def add_one():
    State.count += slider.value
    count_label.set_text(f"Count: {State.count}")  
def sub_one():
    State.count -= slider.value
    count_label.set_text(f"Count: {State.count}")
def reset():
    State.count = 0
    count_label.set_text(f"Count: {State.count}")

# ------------------- LAYOUT ------------------------
with ui.row().classes("w-full"):
    with ui.column().classes("flex-1"):
        # Greeting card
        with ui.card().classes("h-65 w-full"):
            input_field = ui.input("Enter your name")
            ui.button("Greet Me!", color="green", on_click=greet)

    with ui.column().classes("flex-1"):
        # Counter card
        with ui.card().classes("h-65 w-full"):
            count_label = ui.label("Count: 0").classes("text-lg")
            with ui.row():
                ui.button("Add one", color="blue", on_click=add_one)
                ui.button("Reset", color="red", on_click=reset)
            label_slider = ui.label("Step: 5").classes("text-lg")
            slider = ui.slider(min=1, max=10, value=5)
            slider.on("update:model-value", lambda: label_slider.set_text(f"Step: {slider.value}"))

# ------------------- ADDITION ------------------------
ui.label("Addition").classes("text-xl mt-4 font-bold")
with ui.row():
    n1 = ui.number("Number 1", value=0).classes("w-24")
    ui.label("+").classes("text-lg")
    n2 = ui.number("Number 2", value=0).classes("w-24")
    ui.label("=").classes("text-lg")
    add_result = ui.label("0").classes("text-lg")

def add_nums():
    total = n1.value + n2.value
    add_result.set_text(str(total))

ui.button("Add", color="primary", on_click=add_nums)
n1.on("update:model-value", lambda: add_nums())
n2.on("update:model-value", lambda: add_nums())  

# ------------------- SUBTRACTION ------------------------
ui.label("Subtraction").classes("text-xl mt-4 font-bold")
with ui.row():
    s1 = ui.number("Number 1", value=0).classes("w-24")
    ui.label("-").classes("text-lg")
    s2 = ui.number("Number 2", value=0).classes("w-24")
    ui.label("=").classes("text-lg")
    sub_result = ui.label("0").classes("text-lg")

def sub_nums():
    total = s1.value - s2.value
    sub_result.set_text(str(total))

ui.button("Subtract", color="primary", on_click=sub_nums)
s1.on("update:model-value", lambda: sub_nums())
s2.on("update:model-value", lambda: sub_nums())

# ------------------- MULTIPLICATION ------------------------
ui.label("Multiplication").classes("text-xl mt-4 font-bold")
with ui.row():
    m1 = ui.number("Number 1", value=0).classes("w-24")
    ui.label("×").classes("text-lg")
    m2 = ui.number("Number 2", value=0).classes("w-24")
    ui.label("=").classes("text-lg")
    mul_result = ui.label("0").classes("text-lg")

def mul_nums():
    total = m1.value * m2.value
    mul_result.set_text(str(total))

ui.button("Multiply", color="primary", on_click=mul_nums)
m1.on("update:model-value", lambda: mul_nums())
m2.on("update:model-value", lambda: mul_nums())

# ------------------- DARK MODE ------------------------
ui.switch(
    "Dark mode",
    on_change=lambda e: ui.dark_mode().enable() if e.value else ui.dark_mode().disable()
)

ui.run(title="Intro to NiceGUI")





'''from nicegui import ui

ui.label("Welcome to nicegui!").style("color: purple; font-size: 40px")

# Create a greeting

# ------------------- GREETING ------------------------

def greet():
    name = input_field.value.strip()
    msg = f"Hello, {name or "stranger"}"
    ui.notify(msg) # Create a popup


# ------------------- COUNTER ------------------------
# Create a counter
class State:
    count = 0

def add_one():
    State.count += slider.value
    count_label.text = f"Count: {State.count}"

def reset():
    State.count = 0
    count_label.text = f"Count: {State.count}"

# ------------------- LAYOUT ------------------------
with ui.row().classes("w-full"):
    with ui.column().classes("flex-1"):
        # Greeting card
        with ui.card().classes("h-65 w-full"):
            input_field = ui.input("Enter your name")
            ui.button("Greet Me!", color="green", on_click=greet)

    with ui.column().classes("flex-1"):
    # Counter card
        with ui.card().classes("h-65 w-full"):
            count_label = ui.label("Count: 0").classes("text-lg")
            # Create a row
            with ui.row():
                ui.button("Add one", color="blue", on_click=add_one)
                ui.button("Reset", color="red", on_click=reset)
            label_slider = ui.label("Step: 5").classes("text-lg")
            slider = ui.slider(min=1, max=10, value=5)
            slider.on("update:model-value", lambda: label_slider.set_text(f"Step: {slider.value}"))

#------------ADD-----------------
n1 = ui.number("Number 1", value=0).classes("w-24")
ui.label("+").classes("text-lg")
n2 = ui.number("Number 2", value=0).classes("w-24")
ui.label("=").classes("text-lg")
result = ui.label("0").classes("text-lg")

def add_nums():
    total = (n1.value) + (n2.value)
    result.set_text(str(total))
ui.button("Add", color = "primary", on_click = add_nums)

n1.on("update:model-value", lambda: add_nums())
n2.on("update.model-value", lambda: add_nums())
#------------SUBTRACT-----------------
n2 = ui.number("Number 1", value = 0). classes("w-24")
ui.label("-").classes("text-lg")
n3 = ui.number("Number 1", value = 0).classes("w-24")
ui.label("=").classes("text-lg")
result = ui.label("0").classes("text-lg")

def sub_nums():
    total = (n2.value) - (n3.value)
    result.set_text(str(total))
ui.button("Subtract", color = "primary", on_click = sub_nums)
n2.on("update:model-value", lambda: sub_nums())
n3.on("update.model-value", lambda: sub_nums())

#------------MULTIPLY-----------------
n4 = ui.number("Number-1", value = 0).classes("w-24")
ui.label("x").classes("w-24")
n5 = ui.number("Number-1", value = 0).classes("w-24")
ui.label("=").classes("text-lg")
result = ui.label("0").classes("text-lg")

def mul_nums():
    total = (n4.value) * (n5.value)
    result.set_text(str(total))
ui.button("Multiply", color = "primary", on_click = mul_nums)
n4.on("update:model-value", lambda: mul_nums())
n5.on("update.model-value", lambda: mul_nums())

ui.switch("Dark mode", 
          on_change=lambda e: ui.dark_mode().enable() if e.value else ui.dark_mode().disable())

ui.run(title="Intro to nicegui")'''