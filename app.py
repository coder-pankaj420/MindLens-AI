from flask import Flask, render_template, request, redirect, url_for, session
from models.user import db, User
from models.journal import Journal
from utils.emotion_detector import detect_emotion
from utils.ai_advisor import get_ai_analysis
from utils.screener_ai import get_screener_analysis
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from models.screening_result import ScreeningResult


app = Flask(__name__)
app.secret_key = "mindlens_secret_key"

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///mindlens.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


@app.route("/")
def home():

    username = session.get("user_name")

    return render_template(
        "index.html",
        username=username
        
)
    


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if not user:
            return "User not found!"

        if check_password_hash(user.password, password):

            session["user_name"] = user.name
            session["user_id"] = user.id

            return redirect(url_for("home"))

        return "Incorrect Password!"

    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]
        
        
        
        if password != confirm_password:
            return "Passwords do not match!"
        
        hashed_password = generate_password_hash(password)
        
        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            return "Email already registered!"

        user = User(
            name=name,
            email=email,
            password=hashed_password
        )

        db.session.add(user)
        db.session.commit()

        return redirect(url_for("login"))

    return render_template("register.html")

@app.route("/journal", methods=["GET", "POST"])
def journal():
    
    if "user_id" not in session:

        return redirect(
            url_for("login")
        )

    if request.method == "POST":

        
        content = request.form["content"]

        emotion, confidence = detect_emotion(content)
        analysis = get_ai_analysis(content)
        
        insight = ""
        recommendation = ""
        mental_exercises = ""
        therapy = ""

        try:

            insight = (
                analysis.split("INSIGHT:")[1]
                .split("RISK_LEVEL:")[0]
                .strip()
            )

            recommendation = (
                analysis.split("RECOMMENDATION:")[1]
                .split("MENTAL_EXERCISES:")[0]
                .strip()
            )

            mental_exercises = (
                analysis.split("MENTAL_EXERCISES:")[1]
                .split("THERAPY_SUGGESTION:")[0]
                .strip()
            )

            therapy = (
                analysis.split("THERAPY_SUGGESTION:")[1]
                .strip()
            )

        except:
            pass
                
        if "RISK_LEVEL:" in analysis:

            risk_level = (
                analysis.split("RISK_LEVEL:")[1]
                .split("RECOMMENDATION:")[0]
                .strip()
            )

        else:
            risk_level = "Unknown"

        entry = Journal(
            title="Journal Entry",
            content=content,
            emotion=emotion,
            confidence=confidence,
            risk_level=risk_level,
            ai_insight=analysis,
            user_id=session["user_id"]
            
        )

        db.session.add(entry)
        db.session.commit()

        current_time = datetime.now().strftime(
            "%d %b %Y • %I:%M %p"
        )

        return render_template(
            "analysis.html",
            title="Journal Entry",
            content=content,
            emotion=emotion,
            insight=insight,
            recommendation=recommendation,
            mental_exercises=mental_exercises,
            therapy=therapy,
            risk_level=risk_level,
            current_time=current_time
        )

    return render_template("journal.html")

@app.route("/screener", methods=["GET", "POST"])
def screener():
    
    if "user_id" not in session:

        return redirect(
            url_for("login")
        )

    if request.method == "POST":

        stress = int(request.form["stress"])
        sleep = int(request.form["sleep"])
        motivation = int(request.form["motivation"])
        anxiety = int(request.form["anxiety"])
        exhaustion = int(request.form["exhaustion"])

        score = (
            stress +
            sleep +
            motivation +
            anxiety +
            exhaustion
        )

        analysis = get_screener_analysis(
            stress,
            sleep,
            motivation,
            anxiety,
            exhaustion
        )
        
        insight = ""
        recommendation = ""
        mental_exercises = ""
        therapy = ""

        try:

            insight = (
                analysis.split("INSIGHT:")[1]
                .split("RISK_LEVEL:")[0]
                .strip()
            )

            risk_level = (
                analysis.split("RISK_LEVEL:")[1]
                .split("RECOMMENDATION:")[0]
                .strip()
            )

            recommendation = (
                analysis.split("RECOMMENDATION:")[1]
                .split("MENTAL_EXERCISES:")[0]
                .strip()
            )

            mental_exercises = (
                analysis.split("MENTAL_EXERCISES:")[1]
                .split("THERAPY_SUGGESTION:")[0]
                .strip()
            )

            therapy = (
                analysis.split("THERAPY_SUGGESTION:")[1]
                .strip()
            )

        except:

            risk_level = "Unknown"
            
            
            
        result = ScreeningResult(
            user_id=session["user_id"],
            wellness_score=score,
            risk_level=risk_level,
            ai_insight=analysis
        )

        db.session.add(result)
        db.session.commit()
            
        return render_template(
            "screener_result.html",
            score=score,
            risk_level=risk_level,
            insight=insight,
            recommendation=recommendation,
            mental_exercises=mental_exercises,
            therapy=therapy
        )
        
       

    return render_template(
        "screener.html"
    )
    
@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:

        return redirect(
            url_for("login")
        )

    journals = Journal.query.filter_by(
        user_id=session["user_id"]
    ).all()

    screenings = ScreeningResult.query.filter_by(
        user_id=session["user_id"]
    ).all()
    
    wellness_scores = []

    for screening in screenings:

        wellness_scores.append(
            screening.wellness_score
        )

    total_journals = len(journals)

    latest_emotion = (
        journals[-1].emotion
        if journals
        else "No Data"
    )

    latest_risk = (
        screenings[-1].risk_level
        if screenings
        else "No Data"
    )

    latest_score = (
        screenings[-1].wellness_score
        if screenings
        else 0
    )
    
    emotion_counts = {}

    for journal in journals:

        emotion = journal.emotion

        if emotion in emotion_counts:

            emotion_counts[emotion] += 1

        else:

            emotion_counts[emotion] = 1
            
            
    print(emotion_counts)
    
    heatmap_data = {}

    for journal in journals:

        day = journal.created_at.strftime("%a")

        if day in heatmap_data:

            heatmap_data[day] += 1

        else:

            heatmap_data[day] = 1
    
    
    return render_template(
        "dashboard.html",
        total_journals=total_journals,
        latest_emotion=latest_emotion,
        latest_risk=latest_risk,
        latest_score=latest_score,
        journals=journals,
        screenings=screenings,
        emotion_counts=emotion_counts,
        wellness_scores=wellness_scores,
        heatmap_data=heatmap_data
    )

@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("home"))


if __name__ == "__main__":

    with app.app_context():
        db.create_all()

    app.run(debug=True)