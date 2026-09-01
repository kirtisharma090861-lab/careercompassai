from flask import Flask, render_template, request, send_from_directory,jsonify
import os
app = Flask(__name__, template_folder=".")
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/student.html")
def student():
    return render_template("student.html")
@app.route("/assessment.html")
def assessment():
    return render_template("assessment.html")
@app.route("/results.html")
def results():
    return render_template("results.html")
@app.route("/chatbot.html")
def chatbot():
    return render_template("chatbot.html")
@app.route("/style.css")
def css():
    return send_from_directory(".", "style.css")
@app.route("/chatbot.js")
def chatbot_js():
    return send_from_directory(".","chatbot.js")
@app.route("/images/<path:filename>")
def images(filename):
    return send_from_directory("images", filename)
@app.route("/save-student", methods=["POST"])
def save_student():
    student_data = {
        "name": request.form.get("name"),
        "age": request.form.get("age"),
        "grade": request.form.get("grade"),
        "stream": request.form.get("stream"),
        "goal": request.form.get("goal"),
        "science_combination": request.form.get("scienceCombination")
    }
    print("\n========== STUDENT ==========")
    print(student_data)
    print("=============================")
    return render_template(
        "assessment.html",
        student=student_data
    )
@app.route("/assessment-submit", methods=["POST"])
def assessment_submit():

    answers = request.form

    stream = answers.get("stream", "").strip().lower()

    academic_score = sum(
        int(answers.get(f"academic_{i}", 0))
        for i in range(1, 13)
    )

    skill_score = sum(
        int(answers.get(f"skill_{i}", 0))
        for i in range(1, 11)
    )

    personality_score = sum(
        int(answers.get(f"personality_{i}", 0))
        for i in range(1, 11)
    )

    interest_score = sum(
        int(answers.get(f"interest_{i}", 0))
        for i in range(1, 9)
    )

    interests = {
        "Technology & Computing": int(answers.get("interest_1", 0)),
        "Science & Research": int(answers.get("interest_2", 0)),
        "Business & Finance": int(answers.get("interest_3", 0)),
        "People & Society": int(answers.get("interest_4", 0)),
        "Creative Fields": int(answers.get("interest_5", 0)),
        "Law & Public Policy": int(answers.get("interest_6", 0)),
        "Helping People": int(answers.get("interest_7", 0)),
        "Hands-on Work": int(answers.get("interest_8", 0))
    }

    strongest_interest = max(
        interests,
        key=interests.get
    )


    # =====================================
    # COMMERCE
    # =====================================

    if stream == "commerce":

        if strongest_interest == "Business & Finance":

            career_matches = [
                ("Financial Analyst", "Finance, analysis and decision making"),
                ("Business Analyst", "Business, data and problem solving"),
                ("Investment Analyst", "Finance, research and strategy"),
                ("Chartered Accountant", "Accounting, finance and analytical thinking"),
                ("Management Consultant", "Business strategy and problem solving")
            ]

        elif strongest_interest == "Technology & Computing":

            career_matches = [
                ("FinTech Analyst", "Technology combined with finance"),
                ("Business Analyst", "Business, technology and data"),
                ("Data Analyst", "Data analysis and decision making"),
                ("FinTech Specialist", "Finance and technology"),
                ("Product Manager", "Business, technology and leadership")
            ]

        else:

            career_matches = [
                ("Marketing Manager", "Business, communication and creativity"),
                ("Human Resources Specialist", "People, communication and business"),
                ("Entrepreneur", "Business, leadership and creativity"),
                ("Economist", "Economics, analysis and research"),
                ("Management Consultant", "Strategy, business and problem solving")
            ]


    # =====================================
    # SCIENCE
    # =====================================

    elif stream == "science":

        if strongest_interest == "Technology & Computing":

            career_matches = [
                ("Software Developer", "Technology and problem solving"),
                ("Data Scientist", "Technology, mathematics and analysis"),
                ("AI / Machine Learning Engineer", "Technology, mathematics and research"),
                ("Cybersecurity Analyst", "Technology and investigation"),
                ("Computer Engineer", "Computing, mathematics and technical problem solving")
            ]

        elif strongest_interest == "Science & Research":

            career_matches = [
                ("Research Scientist", "Scientific investigation and analysis"),
                ("Biotechnologist", "Biology, research and innovation"),
                ("Pharmacologist", "Science, medicine and research"),
                ("Environmental Scientist", "Science and environmental problem solving"),
                ("Laboratory Scientist", "Scientific analysis and investigation")
            ]

        else:

            career_matches = [
                ("Doctor", "Science, problem solving and helping people"),
                ("Engineer", "Science, mathematics and problem solving"),
                ("Research Scientist", "Science, analysis and investigation"),
                ("Data Scientist", "Mathematics, technology and analysis"),
                ("Biotechnologist", "Science, biology and research")
            ]


    # =====================================
    # HUMANITIES
    # =====================================

    elif stream == "humanities" or stream == "arts":

        if strongest_interest == "People & Society":

            career_matches = [
                ("Psychologist", "Human behaviour and understanding people"),
                ("Sociologist", "Society, research and human behaviour"),
                ("Human Resources Specialist", "People, communication and organisation"),
                ("Social Researcher", "Research and understanding society"),
                ("Counsellor", "Communication and helping people")
            ]

        elif strongest_interest == "Creative Fields":

            career_matches = [
                ("Graphic Designer", "Creativity and visual communication"),
                ("Content Creator", "Creativity, communication and media"),
                ("Writer / Editor", "Communication and creativity"),
                ("UX/UI Designer", "Design, technology and users"),
                ("Media Professional", "Storytelling, creativity and media")
            ]

        elif strongest_interest == "Law & Public Policy":

            career_matches = [
                ("Lawyer", "Law, analysis and communication"),
                ("Policy Analyst", "Research and public policy"),
                ("Legal Researcher", "Research and law"),
                ("Political Analyst", "Politics, research and communication"),
                ("Civil Services Professional", "Governance and public service")
            ]

        else:

            career_matches = [
                ("Psychologist", "Human behaviour and communication"),
                ("Lawyer", "Law, analysis and communication"),
                ("Journalist", "Research, writing and communication"),
                ("Teacher / Educator", "Communication and helping people"),
                ("Policy Analyst", "Research, society and public policy")
            ]


    # =====================================
    # FALLBACK
    # =====================================

    else:

        career_matches = [
            ("Business Analyst", "Business, data and problem solving"),
            ("Software Developer", "Technology and problem solving"),
            ("Psychologist", "Human behaviour and communication"),
            ("Marketing Specialist", "Business, creativity and communication"),
            ("Researcher", "Analysis, investigation and learning")
        ]
    return render_template(
        "results.html",
        stream=stream,
        academic_score=academic_score,
        skill_score=skill_score,
        personality_score=personality_score,
        interest_score=interest_score,
        strongest_interest=strongest_interest,
        career_matches=career_matches
    )
@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    message = data.get("message", "").lower()

    stream = data.get("stream", "Unknown")
    strongest_interest = data.get("strongest_interest", "Unknown")

    academic_score = data.get("academic_score", 0)
    skill_score = data.get("skill_score", 0)
    personality_score = data.get("personality_score", 0)
    interest_score = data.get("interest_score", 0)


    # WHY WAS THIS RESULT GIVEN?
    if "why" in message:

        reply = (
            f"Your result is based on several parts of your assessment. "
            f"You selected the {stream} stream, and your strongest "
            f"interest area was {strongest_interest}. "
            f"Your scores were Academics: {academic_score}/60, "
            f"Skills: {skill_score}/50, "
            f"Personality: {personality_score}/50, "
            f"and Interests: {interest_score}/40. "
            f"These factors are combined to create your career matches."
        )


    # CAREER QUESTIONS
    elif "career" in message or "careers" in message or "options" in message:
        if stream.lower() == "humanities":
            if strongest_interest == "People & Society":
                reply = (
                    "Based on your Humanities stream and your strongest "
                    "interest in People & Society, your results point "
                    "towards careers such as Psychology, Sociology, "
                    "Human Resources, Social Research and Counselling."
                )

            elif strongest_interest == "Creative Fields":
                reply = (
                    "Based on your Humanities stream and your interest "
                    "in Creative Fields, possible career directions "
                    "include Graphic Design, Content Creation, Writing, "
                    "UX/UI Design and Media."
                )
            elif strongest_interest == "Law & Public Policy":
                reply = (
                    "Based on your Humanities stream and your interest "
                    "in Law & Public Policy, possible careers include "
                    "Law, Policy Analysis, Legal Research, Political "
                    "Analysis and Civil Services."
                )
            else:
                reply = (
                    f"Based on your Humanities stream and your strongest "
                    f"interest in {strongest_interest}, your assessment "
                    f"suggests exploring careers that combine your "
                    f"interests with your strengths."
                )
        elif stream.lower() == "commerce":
            reply = (
                f"Based on your Commerce stream and your strongest "
                f"interest in {strongest_interest}, possible career "
                f"areas include finance, business, economics, marketing "
                f"and management."
            )
        elif stream.lower() == "science":
            reply = (
                f"Based on your Science stream and your strongest "
                f"interest in {strongest_interest}, possible career "
                f"areas include research, technology, engineering, "
                f"medicine and data-related fields."
            )
        else:
            reply = (
                f"Your selected stream is {stream}, with "
                f"{strongest_interest} as your strongest interest. "
                f"These factors are used to identify possible career paths."
            )
    # PERSONALITY
    elif "personality" in message:
        reply = (
            f"Your personality score was {personality_score}/50. "
            f"This is one of the four areas used by CareerCompassAI. "
            f"It is considered together with your academics, skills "
            f"and interests rather than being used on its own."
        )
    # ACADEMICS
    elif "academic" in message or "academics" in message:
        reply = (
            f"Your academic score was {academic_score}/60. "
            f"This shows how you performed in the academic part of "
            f"the assessment. CareerCompassAI combines this with your "
            f"skills, personality and interests."
        )
    # SKILLS
    elif "skill" in message or "skills" in message:
        reply = (
            f"Your skills score was {skill_score}/50. "
            f"This is considered alongside your academic performance, "
            f"personality and interests when suggesting careers."
        )
    # INTERESTS
    elif "interest" in message or "interests" in message:

        reply = (
            f"Your strongest interest area was {strongest_interest}. "
            f"Your overall interest score was {interest_score}/40. "
            f"This helped determine which career areas were most "
            f"relevant to your assessment."
        )
    # RESULTS
    elif "result" in message or "assessment" in message:
        reply = (
            f"Your assessment was based on four areas. "
            f"Your scores were Academics: {academic_score}/60, "
            f"Skills: {skill_score}/50, "
            f"Personality: {personality_score}/50, "
            f"and Interests: {interest_score}/40. "
            f"Your strongest interest was {strongest_interest}, "
            f"and you selected the {stream} stream."
        )
    # HELLO
    elif "hello" in message or "hi" in message:
        reply = (
            f"Hi! 👋 I have your assessment results. "
            f"You selected the {stream} stream and your strongest "
            f"interest is {strongest_interest}. "
            f"Ask me about your careers, scores or results!"
        )
    # DEFAULT
    else:
        reply = (
            f"Based on your assessment, you are in the {stream} stream "
            f"and your strongest interest is {strongest_interest}. "
            f"You can ask me about your career options, personality "
            f"score, academic score, skills or interests."
        )
    return jsonify({
        "reply": reply
    })
if __name__ == "__main__":
    app.run(debug=True)