from flask import Flask, render_template
app = Flask(__name__)
@app.route('/')
def head():
     return render_template('index.html', number1=45, number2=100 )

@app.route('/sum')
def sum():
     value1 = 50
     value2 = 120
     sum = value1 + value2
     return render_template('body.html', value1 = value1 , value2 = value2, sum = sum)


if __name__== "__main__":
     app.run(debug=True)
     # app.run(debug=True, port=30000)
     # app.run(host= '0.0.0.0', port=80)