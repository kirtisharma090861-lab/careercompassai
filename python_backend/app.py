from flask import Flask, render_template,request
app=Flask(_name_)
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/student")
def student():
    return render_template("student.html")
@app.route("/save-student",methods=["POST"])
def save_student():
    name=request.form.get("name")
    age=request.form.get("age")
    grade=request.form.get("grade")
    stream=request.form.get("stream")
    goal=request.form.get("goal")
    science_combination= request.form.get("scienceCombination")
    print("/n---STUDENT PROFILE---")
    print("Name:",name)
    print("Age:",age)
    print("Grade:",grade)
    print("Stream:",stream)
    print("Goal:",goal)
    print("Science combination:",science_combination)
    return "Student information successfully received!"
if _name_=="_main_":
    app.run(debug=True)