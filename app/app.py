from flask import Flask, render_template
import requests

app=Flask(__name__)

def get_random_user():
    r = requests.get("https://randomuser.me/api/")
    data = r.json()["results"][0]
    return {
        "nombre": f"{data['name']['first']} {data['name']['last']}",
        "pais": data["location"]["country"],
        "email": data["email"],
        "foto": data["picture"]["large"],
    }

@app.route("/")
def index():
    usuario = get_random_user()
    return render_template("index.html", usuario=usuario)
           

if __name__=='__main__':
    app.run(debug=True,port=5022)
    