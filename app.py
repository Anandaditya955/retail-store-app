
from flask import Flask, request, redirect, render_template_string, session

app = Flask(__name__)
app.secret_key = "secret123"

# ---------------- PRODUCTS ----------------
products = [
    {
        "id": 1,
        "name": "Sunflower Oil",
        "price": 120,
        "image": "https://images.unsplash.com/photo-1474979266404-7eaacbcd87c5"
    },
    {
        "id": 2,
        "name": "Toor Dal",
        "price": 90,
        "image": "https://images.unsplash.com/photo-1586201375761-83865001e31c"
    },
    {
        "id": 3,
        "name": "Basmati Rice",
        "price": 150,
        "image": "https://images.unsplash.com/photo-1516685018646-549d52f3b5c0"
    },
    {
        "id": 4,
        "name": "Sugar",
        "price": 60,
        "image": "https://images.unsplash.com/photo-1551024601-bec78aea704b"
    }
]

# ---------------- FAKE DATABASE ----------------
users = {}

# ---------------- LOGIN PAGE ----------------
login_page = """
<!DOCTYPE html>
<html>
<head>
    <title>Retail Store Login</title>

    <style>
        body {
            margin: 0;
            padding: 0;
            font-family: Arial;
            background: linear-gradient(to right, #11998e, #38ef7d);
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
        }

        .container {
            background: white;
            padding: 40px;
            border-radius: 20px;
            width: 350px;
            box-shadow: 0px 10px 30px rgba(0,0,0,0.2);
        }

        h1 {
            text-align: center;
            color: #11998e;
            margin-bottom: 30px;
        }

        input {
            width: 100%;
            padding: 12px;
            margin-top: 10px;
            border-radius: 10px;
            border: 1px solid #ccc;
            font-size: 16px;
        }

        button {
            width: 100%;
            padding: 12px;
            margin-top: 20px;
            background: #11998e;
            color: white;
            border: none;
            border-radius: 10px;
            font-size: 18px;
            cursor: pointer;
        }

        button:hover {
            background: #0f7f73;
        }

        a {
            text-decoration: none;
            color: #11998e;
            font-weight: bold;
        }

        p {
            text-align: center;
        }
    </style>
</head>
<body>

<div class="container">
    <h1>🛒 Retail Store</h1>

    <form method="POST">
        <input type="email" name="email" placeholder="Enter Email" required>

        <input type="password" name="password" placeholder="Enter Password" required>

        <button type="submit">Login</button>
    </form>

    <p>
        New User?
        <a href="/signup">Signup</a>
    </p>

    <p style="color:red;">{{msg}}</p>
</div>

</body>
</html>
"""

# ---------------- SIGNUP PAGE ----------------
signup_page = """
<!DOCTYPE html>
<html>
<head>
    <title>Signup</title>

    <style>
        body {
            margin: 0;
            padding: 0;
            font-family: Arial;
            background: linear-gradient(to right, #56ab2f, #a8e063);
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
        }

        .container {
            background: white;
            padding: 40px;
            border-radius: 20px;
            width: 350px;
            box-shadow: 0px 10px 30px rgba(0,0,0,0.2);
        }

        h1 {
            text-align: center;
            color: #2e7d32;
            margin-bottom: 30px;
        }

        input {
            width: 100%;
            padding: 12px;
            margin-top: 10px;
            border-radius: 10px;
            border: 1px solid #ccc;
            font-size: 16px;
        }

        button {
            width: 100%;
            padding: 12px;
            margin-top: 20px;
            background: #2e7d32;
            color: white;
            border: none;
            border-radius: 10px;
            font-size: 18px;
            cursor: pointer;
        }

        button:hover {
            background: #1b5e20;
        }

        a {
            text-decoration: none;
            color: #2e7d32;
            font-weight: bold;
        }
    </style>
</head>
<body>

<div class="container">
    <h1>Create Account</h1>

    <form method="POST">
        <input type="email" name="email" placeholder="Enter Email" required>

        <input type="password" name="password" placeholder="Enter Password" required>

        <button type="submit">Signup</button>
    </form>

    <p>
        Already have account?
        <a href="/">Login</a>
    </p>

    <p style="color:green; text-align:center;">{{msg}}</p>
</div>

</body>
</html>
"""

# ---------------- HOME PAGE ----------------
home_page = """
<!DOCTYPE html>
<html>
<head>
    <title>Retail Store</title>

    <style>

        body {
            margin: 0;
            font-family: Arial;
            background: #f4f4f4;
        }

        .navbar {
            background: #11998e;
            color: white;
            padding: 20px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .navbar a {
            color: white;
            text-decoration: none;
            background: red;
            padding: 10px 20px;
            border-radius: 10px;
        }

        .welcome {
            padding: 20px;
            font-size: 22px;
            color: #333;
        }

        .products {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            padding: 20px;
        }

        .card {
            background: white;
            border-radius: 20px;
            overflow: hidden;
            box-shadow: 0px 5px 15px rgba(0,0,0,0.2);
            transition: 0.3s;
        }

        .card:hover {
            transform: scale(1.05);
        }

        .card img {
            width: 100%;
            height: 220px;
            object-fit: cover;
        }

        .card-body {
            padding: 20px;
        }

        .price {
            color: green;
            font-size: 22px;
            font-weight: bold;
        }

        .btn {
            display: inline-block;
            margin-top: 10px;
            background: #11998e;
            color: white;
            padding: 10px 20px;
            border-radius: 10px;
            text-decoration: none;
        }

        .cart {
            background: white;
            margin: 20px;
            padding: 20px;
            border-radius: 20px;
            box-shadow: 0px 5px 15px rgba(0,0,0,0.2);
        }

    </style>
</head>
<body>

<div class="navbar">
    <h1>🛍 Retail Store</h1>

    <a href="/logout">Logout</a>
</div>

<div class="welcome">
    Welcome {{user}} 👋
</div>

<div class="products">

{% for p in products %}

<div class="card">

    <img src="{{p['image']}}">

    <div class="card-body">
        <h2>{{p['name']}}</h2>

        <p class="price">₹ {{p['price']}}</p>

        <a class="btn" href="/add/{{p['id']}}">Add To Cart</a>
    </div>

</div>

{% endfor %}

</div>

<div class="cart">

<h2>🛒 Your Cart</h2>

{% for c in cart %}
    <p>
        {{c['name']}} - ₹{{c['price']}}
    </p>
{% endfor %}

<h2>Total: ₹{{total}}</h2>

</div>

</body>
</html>
"""

# ---------------- LOGIN ----------------
@app.route("/", methods=["GET", "POST"])
def login():

    msg = ""

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        if email in users and users[email] == password:
            session["user"] = email
            return redirect("/home")

        else:
            msg = "Invalid Login"

    return render_template_string(login_page, msg=msg)

# ---------------- SIGNUP ----------------
@app.route("/signup", methods=["GET", "POST"])
def signup():

    msg = ""

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        users[email] = password

        msg = "Signup Successful"

    return render_template_string(signup_page, msg=msg)

# ---------------- HOME ----------------
@app.route("/home")
def home():

    if "user" not in session:
        return redirect("/")

    cart = session.get("cart", [])

    total = sum([p["price"] for p in cart])

    return render_template_string(
        home_page,
        user=session["user"],
        products=products,
        cart=cart,
        total=total
    )

# ---------------- ADD TO CART ----------------
@app.route("/add/<int:id>")
def add(id):

    if "cart" not in session:
        session["cart"] = []

    for p in products:

        if p["id"] == id:
            session["cart"].append(p)
            session.modified = True
            break

    return redirect("/home")

# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():

    session.pop("user", None)
    session.pop("cart", None)

    return redirect("/")

# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)
