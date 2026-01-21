from flask import Flask, render_template, request, redirect, session
import mysql.connector

app = Flask(__name__)
app.secret_key = "space_secret"

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="amma",
        database="space_mission_db"
    )

# LOGIN
@app.route("/", methods=["GET","POST"])
def login():
    if request.method=="POST":
        u=request.form["username"]
        p=request.form["password"]

        db=get_db()
        cur=db.cursor(dictionary=True)
        cur.execute("SELECT * FROM users WHERE username=%s AND password=%s",(u,p))
        user=cur.fetchone()
        db.close()

        if user:
            session["role"]=user["role"]
            return redirect("/dashboard")

    return render_template("login.html")

# DASHBOARD
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html", role=session.get("role"))

# MISSIONS
@app.route("/missions", methods=["GET","POST"])
def missions():
    db=get_db()
    cur=db.cursor(dictionary=True)

    if request.method=="POST":
        cur.execute(
            "INSERT INTO missions(name,status,payload) VALUES(%s,%s,%s)",
            (request.form["name"],request.form["status"],request.form["payload"])
        )
        db.commit()

    cur.execute("SELECT * FROM missions")
    missions=cur.fetchall()
    db.close()
    return render_template("missions.html", missions=missions)

# OFFICERS
@app.route("/officers", methods=["GET","POST"])
def officers():
    db=get_db()
    cur=db.cursor(dictionary=True)

    if request.method=="POST":
        cur.execute(
            "INSERT INTO officers(name,rank_name,specialization) VALUES(%s,%s,%s)",
            (request.form["name"],request.form["rank_name"],request.form["specialization"])
        )
        db.commit()

    cur.execute("""
        SELECT o.*, m.name AS mission
        FROM officers o
        LEFT JOIN mission_assignments ma ON o.officer_id=ma.officer_id
        LEFT JOIN missions m ON ma.mission_id=m.mission_id
    """)
    officers=cur.fetchall()
    db.close()
    return render_template("officers.html", officers=officers)

# DISCOVERIES
@app.route("/discoveries", methods=["GET","POST"])
def discoveries():
    db = get_db()
    cur = db.cursor(dictionary=True)

    if request.method == "POST":
        cur.execute(
            """
            INSERT INTO discoveries (title, mission_id, officer_id, discovery_date)
            VALUES (%s, %s, %s, CURDATE())
            """,
            (
                request.form["title"],
                request.form["mission_id"],
                request.form["officer_id"]
            )
        )
        db.commit()

    cur.execute("""
        SELECT d.title,
               m.name AS mission,
               o.name AS officer,
               d.discovery_date
        FROM discoveries d
        JOIN missions m ON d.mission_id = m.mission_id
        JOIN officers o ON d.officer_id = o.officer_id
        ORDER BY d.discovery_date DESC
    """)
    discoveries = cur.fetchall()

    cur.execute("SELECT mission_id, name FROM missions")
    missions = cur.fetchall()

    cur.execute("SELECT officer_id, name FROM officers")
    officers = cur.fetchall()

    db.close()

    return render_template(
        "discoveries.html",
        discoveries=discoveries,
        missions=missions,
        officers=officers
    )

@app.route("/assign", methods=["GET", "POST"])
def assign():
    db = get_db()
    cur = db.cursor(dictionary=True)

    if request.method == "POST":
        officer_id = request.form["officer_id"]
        mission_id = request.form["mission_id"]

        # Assign officer to mission
        cur.execute(
            "INSERT INTO mission_assignments (officer_id, mission_id) VALUES (%s, %s)",
            (officer_id, mission_id)
        )

        # Update officer status
        cur.execute(
            "UPDATE officers SET status='ASSIGNED' WHERE officer_id=%s",
            (officer_id,)
        )

        db.commit()
        db.close()
        return redirect("/officers")

    # Get FREE officers
    cur.execute("SELECT officer_id, name FROM officers WHERE status='FREE'")
    free_officers = cur.fetchall()

    # Get missions (not completed)
    cur.execute("SELECT mission_id, name FROM missions WHERE status!='COMPLETED'")
    missions = cur.fetchall()

    db.close()

    return render_template(
        "assign.html",
        free_officers=free_officers,
        missions=missions
    )

if __name__=="__main__":
    app.run(debug=True)
