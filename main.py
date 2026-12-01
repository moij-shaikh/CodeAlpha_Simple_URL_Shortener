import string
import secrets
from database import db , Urls
from sqlalchemy import select
from flask import Flask , render_template, request , redirect
app=Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

def generate_code():
    character=string.ascii_letters + string.digits
    code=""
    for i in range(6):
        code += secrets.choice(character)
    return code

@app.route("/api/shorten",methods=["POST"])
def shorten_url():
    data=request.get_json()
    url=data.get("url")
    
    while True:
        code=generate_code()
        existing=db.scalar(select(Urls).where(Urls.short_code == code))
        if existing is None:
            break
    short_url=request.host_url + code
    
    new_url=Urls(original_url=url, short_code =code)
    db.add(new_url)
    db.commit()
    return short_url

@app.route("/<short_code>")
def redirect_url(short_code):
    url=db.scalar(select(Urls).where(Urls.short_code == short_code))
    if url is None:
        return "Short URL Not found. ", 404
    return redirect(url.original_url)

if __name__ == "__main__":
    app.run(debug=True)