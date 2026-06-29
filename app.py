from bottle import Bottle 

app = Bottle() 

@app.route('/')
def index ():
    return "Hello World from Bottle"  

if__name=="__main__": 
app.run(host="128.0.0.1" port=8080. debug=True, reloader=true) 