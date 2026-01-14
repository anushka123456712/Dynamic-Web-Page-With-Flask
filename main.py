from flask import Flask, render_template
import random

app= Flask(__name__)
thoughts=["Believe You Can And You Are Halfway There!!- Theodore Roosevelt",
          "Don't Watch The Clock, Do What It Does. Keep Going!!- Sam Levenson",
          "The Only Way To Do Great Work Is To Love What You Do!!- Steve Jobs",
          "Success Is Not Final, Failure Is Not Fatal:It is the courage to continue that counts..!!- Winston Churchill",
          "The Future Belongs To Those Who Believe In The Beauty Of Their Dreams!!- Elleanor Roosevelt"]
@app.route("/")
def home():
    random_thought=random.choice(thoughts)
    name="Anushka"
    return render_template("index.html",username=name,thought=random_thought)



if __name__=="__main__":
    app.run(debug=True)

