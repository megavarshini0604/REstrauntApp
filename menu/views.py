from django.shortcuts import render


FOOD_ITEMS = [
    {
        "name": "Roasted Tomato Bruschetta",
        "category": "Starters",
        "description": "Toasted country bread with roasted tomatoes, basil, and olive oil.",
        "price": "$9",
        "image": "https://images.unsplash.com/photo-1572695157366-5e585ab2b69f?auto=format&fit=crop&w=800&q=85",
    },
    {
        "name": "Garden Falafel",
        "category": "Starters",
        "description": "Crisp herb falafel served with lemon tahini and garden greens.",
        "price": "$11",
        "image": "https://images.unsplash.com/photo-1702116625133-8fc7e0769237?auto=format&fit=crop&w=1200&q=80",
    },
    {
        "name": "Lemon Herb Soup",
        "category": "Starters",
        "description": "A comforting seasonal soup with fresh herbs and warm bread.",
        "price": "$8",
        "image": "https://images.unsplash.com/photo-1547592180-85f173990554?auto=format&fit=crop&w=800&q=85",
    },
    {
        "name": "Ember-Grilled Chicken",
        "category": "Mains",
        "description": "Grilled chicken with roasted vegetables and house-made herb sauce.",
        "price": "$19",
        "image": "https://images.unsplash.com/photo-1532550907401-a500c9a57435?auto=format&fit=crop&w=800&q=85",
    },
    {
        "name": "Mediterranean Grain Bowl",
        "category": "Mains",
        "description": "Grains, chickpeas, crisp vegetables, olives, and lemon dressing.",
        "price": "$16",
        "image": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&w=800&q=85",
    },
    {
        "name": "Creamy Mushroom Pasta",
        "category": "Mains",
        "description": "Fresh pasta with mushrooms, parmesan, and cracked black pepper.",
        "price": "$18",
        "image": "https://images.unsplash.com/photo-1473093295043-cdd812d0e601?auto=format&fit=crop&w=800&q=85",
    },
    {
        "name": "Garden Vegetable Tart",
        "category": "Mains",
        "description": "A flaky tart filled with seasonal vegetables and whipped cheese.",
        "price": "$17",
        "image": "https://images.unsplash.com/photo-1576458088443-04a19bb13da6?auto=format&fit=crop&w=800&q=85",
    },
    {
        "name": "Grilled Halloumi Plate",
        "category": "Mains",
        "description": "Golden halloumi, greens, warm pita, and a bright citrus relish.",
        "price": "$17",
        "image": "https://images.unsplash.com/photo-1529042410759-befb1204b468?auto=format&fit=crop&w=800&q=85",
    },
    {
        "name": "Olive Oil Cake",
        "category": "Desserts",
        "description": "Soft citrus cake finished with berries and lightly sweetened cream.",
        "price": "$9",
        "image": "https://images.unsplash.com/photo-1578985545062-69928b1d9587?auto=format&fit=crop&w=800&q=85",
    },
    {
        "name": "Chocolate Hazelnut Tart",
        "category": "Desserts",
        "description": "Rich chocolate tart with toasted hazelnuts and a pinch of sea salt.",
        "price": "$10",
        "image": "https://images.unsplash.com/photo-1488477181946-6428a0291777?auto=format&fit=crop&w=800&q=85",
    },
    {
        "name": "Seasonal Fruit Bowl",
        "category": "Desserts",
        "description": "Fresh seasonal fruit with mint and a touch of local honey.",
        "price": "$8",
        "image": "https://images.unsplash.com/photo-1490474418585-ba9bad8fd0ea?auto=format&fit=crop&w=800&q=85",
    },
    {
        "name": "Vanilla Panna Cotta",
        "category": "Desserts",
        "description": "Silky vanilla cream with a bright berry compote.",
        "price": "$9",
        "image": "https://images.unsplash.com/photo-1488477181946-6428a0291777?auto=format&fit=crop&w=800&q=85",
    },
]


STAFF = [
    {
        "name": "Maya Bennett",
        "role": "Restaurant Manager",
        "image": "https://images.unsplash.com/photo-1580489944761-15a19d654956?auto=format&fit=crop&w=600&q=85",
    },
    {
        "name": "Daniel Carter",
        "role": "Head Chef",
        "image": "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=600&q=85",
    },
    {
        "name": "Sofia Reyes",
        "role": "Pastry Chef",
        "image": "https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=600&q=85",
    },
    {
        "name": "Ethan Brooks",
        "role": "Sous Chef",
        "image": "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?auto=format&fit=crop&w=600&q=85",
    },
    {
        "name": "Aisha Khan",
        "role": "Guest Experience Lead",
        "image": "https://images.unsplash.com/photo-1531123897727-8f129e1688ce?auto=format&fit=crop&w=600&q=85",
    },
    {
        "name": "Leo Martin",
        "role": "Dining Room Supervisor",
        "image": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&w=600&q=85",
    },
]


def home(request):
    return render(request, "menu/home.html")


def menu_page(request):
    return render(request, "menu/menu_page.html", {"food_items": FOOD_ITEMS})


def administration(request):
    return render(request, "menu/administration.html", {"staff": STAFF})


def contact(request):
    return render(request, "menu/contact.html")