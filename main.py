from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text

app=Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"]="mysql+pysql://root:root123@localhost/school_sys"
app.config["SQLALCHEMY_TRACKS_MODIFICATIONS"]=False

db=SQLAlchemy(app)
class student(db. model):
    id= db. column(db.string(100))

@app.route("/")
def home():
    return "flask=mysql connected"

if__name__="__main__"
    try:
     with app.app_context():
      db.session.execude(text("SELECT1"))
      print("sucsses:database connected")
      db.create_all()
    except Exception as e:
       print("")

       app.run(debug=True)

        