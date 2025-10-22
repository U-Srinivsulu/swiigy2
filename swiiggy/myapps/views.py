from urllib import request
from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout

# Create your views here.

def home(request):
    return render(request, 'home.html')

def product(request):
    return render(request, 'product.html')

def bakery(request):
    return render(request, 'bakery.html')

def waffle(request):
    return render(request,'waffel.html')

def help(request):
    return render(request,'help.html')

def biriyani(request):
    return render(request, 'biriyani.html')

def noodles(request):
    return render(request,'noodles.html')


def signup(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('signup')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, "Account created successfully!")
        return redirect('login')
    return render(request, 'signup.html') 



from django.contrib.auth import login

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("products") 
        else:
            return render(request, "login.html", {"error": "Invalid credentials"})
    return render(request, "login.html")


# Products page view
def products_view(request):
    return render(request, "product.html")
from django.contrib.auth import logout
from django.contrib import messages

def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect('home')

PRODUCTS = {
    1: {"id": 1, "name": "Dosa", "price": 100, "image": "https://res.cloudinary.com/dfnc7bmyb/image/upload/v1757398305/dos_gntm4w.jpg"},
    2: {"id": 2, "name": "Puri", "price": 80, "image": "https://res.cloudinary.com/dfnc7bmyb/image/upload/v1757398312/puri_uzrsit.jpg"},
    3: {"id": 3, "name": "Idly", "price": 80, "image": "https://res.cloudinary.com/dfnc7bmyb/image/upload/v1757414026/idly_bkvaxk.jpg"},
    4: {"id": 4, "name": "Appam", "price": 120, "image": "https://res.cloudinary.com/dfnc7bmyb/image/upload/v1757399193/Appam_z74jza.jpg"},
    5: {"id": 5, "name": "Veg Burger", "price": 120, "image": "https://res.cloudinary.com/dfnc7bmyb/image/upload/v1757399209/pure_veg_yqeu5o.jpg"},
    6: {"id": 6, "name": "Chicken Biryani", "price": 180, "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQe525e4lGllloQk9y1o8RLK-inP9Klymxdog&s"},
    8: {"id": 7, "name": "Paneer Butter Masala", "price": 220, "image": "https://www.indianhealthyrecipes.com/wp-content/uploads/2023/07/paneer-butter-masala-recipe.jpg"},
    9: {"id": 7, "name": "Paneer Butter Masala", "price": 220, "image": "https://www.indianhealthyrecipes.com/wp-content/uploads/2023/07/paneer-butter-masala-recipe.jpg"},
    10: {"id": 7, "name": "Paneer Butter Masala", "price": 220, "image": "https://www.indianhealthyrecipes.com/wp-content/uploads/2023/07/paneer-butter-masala-recipe.jpg"},
    11: {"id": 7, "name": "Paneer Butter Masala", "price": 220, "image": "https://www.indianhealthyrecipes.com/wp-content/uploads/2023/07/paneer-butter-masala-recipe.jpg"},
    12: {"id": 7, "name": "Paneer Butter Masala", "price": 220, "image": "https://www.indianhealthyrecipes.com/wp-content/uploads/2023/07/paneer-butter-masala-recipe.jpg"},
    13: {"id": 7, "name": "Paneer Butter Masala", "price": 220, "image": "https://www.indianhealthyrecipes.com/wp-content/uploads/2023/07/paneer-butter-masala-recipe.jpg"},
}


def _get_cart(request):
    cart = request.session.get("cart", {})

    return cart

def _save_cart(request, cart):
    request.session["cart"] = cart
    request.session.modified = True

def products_view(request):
    products = list(PRODUCTS.values())
    return render(request, "product.html", {"product": product})

def add_to_cart(request, product_id):
    product = PRODUCTS.get(product_id)
    if product is None:
        return redirect("product")
    cart = _get_cart(request)
    key = str(product_id)
    if key in cart:
        cart[key]["quantity"] += 1
    else:
        cart[key] = {
            "id": product["id"],
            "name": product["name"],
            "price": product["price"],
            "image": product["image"], 
            "quantity": 1,
        }
    _save_cart(request, cart)
    return redirect("cart") 

def cart_view(request):
    cart = _get_cart(request)
    items = []
    total = 0
    for k, v in cart.items():
        item_total = v["price"] * v["quantity"]
        total += item_total
        items.append({
            "id": v["id"],
            "name": v["name"],
            "price": v["price"],
            "image": v["image"],
            "quantity": v["quantity"],
            "item_total": item_total,
        })
    return render(request, "cart.html", {"cart_items": items, "total": total})

def remove_from_cart(request, product_id):
    cart = _get_cart(request)
    key = str(product_id)
    if key in cart:
        del cart[key]
        _save_cart(request, cart)
    return redirect("cart")

def address_view(request):
    if request.method == "POST":
        # You can save address details to DB here if needed
        return redirect("order_confirmed")
    return render(request, "address.html")

def order_confirmed_view(request):
    return render(request, "orderconfirmed.html")


