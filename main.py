from pyscript import document

def generate_message(event):
    name = document.getElementById("name").value
    teacher = document.getElementById("teacher").value

    science = float(document.getElementById("science").value)
    math = float(document.getElementById("math").value)
    english = float(document.getElementById("english").value)
    history = float(document.getElementById("history").value)

    average = (science + math + english + history) / 4

    results = f"""
Congratulations, {name}, for graduating from Homeschool Education International Community!

You have graduated with a GWA of {round(average, 2)}

Lots of love from HEIC and {teacher}
"""

    

    document.getElementById("results").innerText = results
