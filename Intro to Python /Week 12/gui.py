from nicegui import ui

ui.label("Welcome to nicegui!").style("color: green; font-szie: 480px")
def greet():
    name = input_field.value.strip()
    msg = (f"Hello, {name or "stranger"}")
    ui.notify(msg) #popup

input_field= ui.input("Enter your name: ")
ui.button("Greet ME!", color = "green", on_click=greet)


#Create a counter 
class State:
    count = 0


count_label = ui.label("Count: 0")

def add_one():
    State.count += 1
    count_label.text = f"Count: {State.count}"

ui.button("Add one!", color = "red", on_click=add_one)

#toDO RESET to 0
def reset_zero():
    State.count = 0  
    count_label.text = f"Count: {State.count}"
ui.button("Reset to 0", color = "Blue", on_click=reset_zero)


ui.run(title = "Intro to NiceGUI")