#variable rule
#building url dynamically
#Jinja 2 Template Engine
'''
Jinja 2 Template Engine
{{}}-expressions to print output in html
{%....%d}-conditions,for loops,if else statements
{#...#}-this is for comments
'''
from flask import Flask ,render_template,request,redirect,url_for
app=Flask(__name__)
@app.route('/home')
def welcome():
    return render_template('index.html')


##Variable rule
@app.route('/success/<int:score>')
def success(score):
    return "<h1>The person has passed and the score is {}</h1>".format(score)
@app.route('/successurl/<int:score>')
def successurl(score):
    res=""
    if score>=50:
        res="PASSED"
    else:
        res="FAILED"
    return render_template('result.html',result=res)
@app.route('/successres/<int:score>')
def successres(score):
    res=""
    if score>=50:
        res="PASSED"
    else:
        res="FAILED"
    exp={'score':score,'res':res}
    return render_template('result1.html',result=exp)

##if condition
@app.route('/successif/<int:score>')
def successif(score):
    return render_template('result2.html',result=score)
@app.route('/submit',methods=['POST','GET'])
def submit():
    total_score=0
    if request.method=='POST':
        science=float(request.form['science'])
        maths=float(request.form['maths'])
        c=float(request.form['c'])
        data_science=float(request.form['datascience'])
        total_score=(science+maths+c+data_science)/4
    else:
        return render_template('getresult.html')
    return redirect(url_for('successres',score=total_score))
if __name__=="__main__":
    app.run(debug=True)