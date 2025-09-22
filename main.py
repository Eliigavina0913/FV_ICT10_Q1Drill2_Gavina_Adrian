def submit_profile():
    name = js.document.getElementById("name").value
    age = js.document.getElementById("age").value
    school = js.document.getElementById("school").value

    output = f"Student Profile:\n----------------\nName: {name}\nAge: {age}\nSchool: {school}"
    js.document.getElementById("output").innerText = output

   # I USED CHATGPT AND COPILOT TO FIX MY CODE