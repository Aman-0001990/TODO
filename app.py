#  render_template use this to render the template html file in ui
from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
# Its can give the premission to access database using python

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///./todo.db"


db= SQLAlchemy(app)

class TODO(db.Model):
    sno=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(200),nullable=False)
    desc=db.Column(db.String(500),nullable=False)
    date_created=db.Column(db.DateTime,default=datetime.utcnow)

    def __repr__(self)->str:
        return f"{self.sno}- {self.title}"




# this the examples of template rendering. Render whole page in this url 
@app.route("/",methods=['GET','POST',])
def hello_world():
    if request.method=='POST':
        title=request.form['title']
        desc=request.form['desc']
        todo=TODO(title=title,desc=desc)
        db.session.add(todo)
        db.session.commit()
    allTodo=TODO.query.all()
    return render_template("index.html",allTodo=allTodo)





@app.route("/show")
def product():
    allTodo=TODO.query.all()
    print(allTodo)
    return "Hi product!"


@app.route("/update/<int:sno>",methods=['GET','POST'])
def update(sno):
    if request.method=='POST':
        title=request.form['title']
        desc=request.form['desc']
        todo=TODO.query.filter_by(sno=sno).first()
        todo.title=title
        todo.desc=desc
        db.session.add(todo)
        db.session.commit()
        return redirect("/")
    todo=TODO.query.filter_by(sno=sno).first()
    allTodo=TODO.query.all()
    return render_template('update.html',todo=todo,allTodo=allTodo)



@app.route("/delete/<int:sno>")
def delete(sno):
    todo=TODO.query.filter_by(sno=sno).first()
    if todo: 
        db.session.delete(todo)
        db.session.commit()
    return redirect("/")




if __name__ == "__main__":
    app.run(debug=True,port=9000)
