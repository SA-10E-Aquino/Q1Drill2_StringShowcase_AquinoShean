from pyscript import when, display, document

@when("click", "#make-message")
def build_profile(event):
    fullname = document.querySelector("#fullname").value
    age = document.querySelector("#age").value
    campus = document.querySelector("#school").value

    # Clear old content to avoid duplicates
    document.querySelector("#profile-box").innerText = ""

    # Demonstrating escape sequences: \" and \t
    message = f"""📘 STUDENT INFORMATION CARD
   \t\"Name\"     : {fullname}
    \t\"Age\"     : {age}
    \t\"School\"  : {campus}

    🔎 Quick Summary:
    Hello, {fullname}! You are {age} years old and studying at {campus}.
    This block of text is written as a multiline string in Python, showing how escape characters like (\\t for tab and \\\" for quotes) 
    can be used inside formatted text
    
    ---End of Profile--
    """

    display(message, target="profile-box")

