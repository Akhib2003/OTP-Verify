from flask import Flask,render_template,request,redirect,url_for,session
from utilize import generate_otp

app=Flask(__name__)
app.secret_key="abc@123"#Required to store data in session

@app.route('/')
def send_page():
    return render_template('index.html')

@app.route("/send_otp",methods=["POST"])
def  send_otp():
    phone = request.form['phone']
    otp = generate_otp()
    session['otp']=otp
    print("Generated OTP(for testing):",otp)
    return redirect(url_for("verify_page"))

@app.route("/verify")
def verify_page():
    return render_template("verify.html")
@app.route("/check_otp",methods=['POST'])
def check_otp():
    user_otp =request.form['otp']
    if str(session['otp'])==user_otp:
        return "✅ OTP verified successfully"
    else:
        return"❌ invalid option"
    
if __name__=="__main__":
    app.run(debug=True)
    
    
    

