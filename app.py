from flask import Flask,render_template,request,session,redirect,url_for
import mysql.connector
import os
from datetime import date
from datetime import datetime

app=Flask(__name__)
app.secret_key="Optimus"

@app.route("/")
def start():
    mydb=mysql.connector.connect(host="localhost",user="root",passwd="",database="onlineflower_db")
    mycursor=mydb.cursor()
    mycursor.execute("select * from flower_tb where category='Birthday'")
    records=mycursor.fetchall()
    mycursor.execute("select * from flower_tb where category='Anniversary'")
    records1=mycursor.fetchall()
    mycursor.execute("select * from flower_tb where category='Christmas'")
    records2=mycursor.fetchall()
    return render_template("index.html",records=records,records1=records1,records2=records2)



@app.route("/search")
def search():
    cat = request.args["cat"]
    mydb=mysql.connector.connect(host="localhost",user="root",passwd="",database="onlineflower_db")
    mycursor=mydb.cursor()
    mycursor.execute("select * from flower_tb where category='"+cat+"'")
    records=mycursor.fetchall()
    return render_template("search.html",cat=cat,records=records,count=mycursor.rowcount)


@app.route("/search1",methods=["post"])
def search1():
    flower = request.form.get("t1")
    mydb=mysql.connector.connect(host="localhost",user="root",passwd="",database="onlineflower_db")
    mycursor=mydb.cursor()
    mycursor.execute("select * from flower_tb where flower='"+flower+"'")
    records=mycursor.fetchall()
    return render_template("search.html",cat=flower,records=records,count=mycursor.rowcount)


@app.route("/search2")
def search2():
    flower = request.args["flower"]
    mydb=mysql.connector.connect(host="localhost",user="root",passwd="",database="onlineflower_db")
    mycursor=mydb.cursor()
    mycursor.execute("select * from flower_tb where flower='"+flower+"'")
    records=mycursor.fetchall()
    return render_template("search.html",cat=flower,records=records,count=mycursor.rowcount)


@app.route("/Detail")
def Detail():
    code = request.args["code"]
    mydb=mysql.connector.connect(host="localhost",user="root",passwd="",database="onlineflower_db")
    mycursor=mydb.cursor()
    mycursor.execute("select * from flower_tb where code='"+code+"'")
    records=mycursor.fetchall()
    return render_template("detail.html",code=code,records=records)


@app.route("/Order")
def Order():
    code = request.args["code"]
    mydb=mysql.connector.connect(host="localhost",user="root",passwd="",database="onlineflower_db")
    mycursor=mydb.cursor()
    mycursor.execute("select count(oid) from order_tb")
    records=mycursor.fetchall()
    oid=0
    for row in records:
        oid=row[0]
    oid=oid+101    

    mycursor.execute("select fname,price from flower_tb where code='"+code+"'")
    records=mycursor.fetchall()
    fname=""
    price=0
    for row in records:
        fname=row[0]
        price=row[1]
    return render_template("order.html",oid=oid,code=code,fname=fname,price=price)


@app.route("/Order_post",methods=["post"])
def Order_post():
    oid=request.form.get("oid")
    ddate=request.form.get("ddate")
    fcode=request.form.get("fcode")
    fname = request.form.get("fname")
    price = request.form.get("price")
    qty = request.form.get("qty")
    tprice = request.form.get("tprice")
    cname = request.form.get("cname")
    phone = request.form.get("phone")
    occasion = request.form.get("occasion")
    address = request.form.get("address")

    book_dt = datetime.strptime(ddate, "%Y-%m-%d")
    cur_dt = datetime.strptime(str(date.today()), "%Y-%m-%d")
    diff = book_dt - cur_dt

    if(diff.days>=3):
        mydb = mysql.connector.connect(host="localhost", user="root", passwd="", database="onlineflower_db")
        mycursor = mydb.cursor()
        mycursor.execute("insert into order_tb values('"+oid+"','"+ddate+"','"+fcode+"','"+fname+"','"+price+"','"+qty+"','"+tprice+"','"+cname+"','"+phone+"','"+occasion+"','"+address+"')")
        mydb.commit()
        return render_template("order.html",msg="Order Placed Successfully")
    else:
        return render_template("order.html",err="Sry! Given Date is too close for Delivery.. Atleast Min 3 Days required for Delivery")


@app.route("/Login")
def Login():
    return render_template("login.html")

@app.route("/Login_post",methods=["post"])
def Login_post():
    loginid=request.form.get("loginid")
    pwd=request.form.get("pwd")
    mydb=mysql.connector.connect(host="localhost",user="root",passwd="",database="onlineflower_db")
    mycursor=mydb.cursor()
    mycursor.execute("select * from login_tb where loginid='"+loginid+"' and pwd='"+pwd+"'")
    records=mycursor.fetchall()
    flag=0
    role=""
    for row in records:
        flag=1
        role=row[2]

    if flag==1:
        if role=="admin":
            return redirect(url_for('Ad_Flower'))
        else:
            session["loginid"]=loginid
			#Dynamically execute a request
            return redirect(url_for('Usr_Gallery'))
    else:
        return render_template("login.html",err="* Invalid LoginId or Password.....Try Again!!")


@app.route("/Ad_Flower")
def Ad_Flower():
    mydb=mysql.connector.connect(host="localhost",user="root",passwd="",database="onlineflower_db")
    mycursor=mydb.cursor()
    mycursor.execute("select count(code) from flower_tb")
    records=mycursor.fetchall()
    code=0
    for row in records:
        code=row[0]
    code=code+1201    
    return render_template("Ad_Flower.html",code=code)

@app.route("/Ad_Flower_post",methods=["post"])
def Ad_Flower_post():
    code=request.form.get("code")
    fname=request.form.get("fname")
    category=request.form.get("category")
    flower=request.form.get("flower")
    mrp = request.form.get("mrp")
    price = request.form.get("price")
    discount = request.form.get("discount")
    detail = request.form.get("detail")
    mydb = mysql.connector.connect(host="localhost", user="root", passwd="", database="onlineflower_db")
    mycursor = mydb.cursor()
    mycursor.execute("insert into flower_tb values('"+code+"','"+fname+"','"+category+"','"+mrp+"','"+price+"','"+discount+"','"+detail+"','"+flower+"')")
    mydb.commit()
    if request.method=='POST':
        if 'file' not in request.files:
            return render_template("Ad_Flower.html",err="No File part")
        file=request.files['file']
        if file.filename=='':
            return render_template("Ad_Flower.html",err='No Selected File')
        else:
            code=request.form.get("code")
            file.save(os.path.join('static/img/',code+".jpg"))
    return redirect(url_for('Ad_Flower'))



@app.route("/Ad_ChangePwd")
def Ad_ChangePwd():
    return render_template("Ad_ChangePwd.html")


@app.route("/Ad_ChangePwd_post",methods=["post"])
def Ad_ChangePwd_post():
    opwd=request.form.get("opwd")
    npwd=request.form.get("npwd")
    cpwd=request.form.get("cpwd")
    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="onlineflower_db")
    mycursor = mydb.cursor()
    mycursor.execute("select pwd from login_tb where loginid='admin'")
    records=mycursor.fetchall()
    dbpwd=""
    for row in records:
        dbpwd=row[0]

        if(dbpwd==opwd):
            if(npwd==cpwd):
                mycursor1=mydb.cursor()
                mycursor1.execute("update login_tb set pwd='"+npwd+"' where loginid='admin' ")
                mydb.commit()
                return render_template("Ad_ChangePwd.html",msg="Password Updated Successfully....")
            else:
                return render_template("Ad_ChangePwd.html",err="Both Password Not matched")
        else:
            return render_template("Ad_ChangePwd.html",err="Old Password Not matched..")



@app.route("/Ad_Order")
def Ad_Order():
    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="onlineflower_db")
    mycursor = mydb.cursor()
    mycursor.execute("select * from order_tb order by oid desc")
    records=mycursor.fetchall()
    return render_template("Ad_Order.html",records=records)






app.run(debug=True)