from pyscript import document, display

def generate_message(event): # generate student profile
    # user inputs
    name = (document.getElementById("name").value)
    age = (document.getElementById("age").value)
    school = (document.getElementById("school").value)

    # multiline string
    profile = f"""
    📌 Student Profile
    -------------------------\n
    Name: {name}\n
    Age: {age}\t(years old)
    School: {school}\\
    -------------------------
    """
    display(profile, target="strings", append=False)
