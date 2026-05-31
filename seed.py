from models import MenuItem

def seed_menu_items(db):
    """Seed initial menu items"""
    
    # Check if items already exist
    if MenuItem.query.first():
        print('Menu items already exist')
        return
    
    menu_items = [
        # Indian cuisine
        MenuItem(name='Butter Chicken', description='Creamy tomato-based chicken curry', category='indian', price=250, is_vegetarian=False, spice_level=3, prep_time=20),
        MenuItem(name='Biryani', description='Fragrant rice with spiced meat', category='indian', price=300, is_vegetarian=False, spice_level=3, prep_time=25),
        MenuItem(name='Palak Paneer', description='Cottage cheese in spinach gravy', category='indian', price=200, is_vegetarian=True, spice_level=2, prep_time=15),
        MenuItem(name='Tandoori Chicken', description='Marinated grilled chicken', category='indian', price=280, is_vegetarian=False, spice_level=4, prep_time=20),
        MenuItem(name='Chole Bhature', description='Chickpeas with fried bread', category='indian', price=150, is_vegetarian=True, spice_level=2, prep_time=15),
        MenuItem(name='Paneer Tikka', description='Cottage cheese kebabs', category='indian', price=220, is_vegetarian=True, spice_level=3, prep_time=15),
        MenuItem(name='Rogan Josh', description='Aromatic meat curry', category='indian', price=270, is_vegetarian=False, spice_level=3, prep_time=20),
        MenuItem(name='Dosa', description='Crispy rice pancake', category='indian', price=120, is_vegetarian=True, spice_level=1, prep_time=10),
        MenuItem(name='Lamb Kebab', description='Grilled lamb meat', category='indian', price=260, is_vegetarian=False, spice_level=3, prep_time=18),
        MenuItem(name='Malai Kofta', description='Cottage cheese balls', category='indian', price=210, is_vegetarian=True, spice_level=2, prep_time=15),
        
        # Chinese cuisine
        MenuItem(name='Fried Rice', description='Stir-fried rice with vegetables', category='chinese', price=180, is_vegetarian=True, spice_level=2, prep_time=12),
        MenuItem(name='Chow Mein', description='Stir-fried noodles', category='chinese', price=200, is_vegetarian=True, spice_level=2, prep_time=12),
        MenuItem(name='Kung Pao Chicken', description='Chicken with peanuts', category='chinese', price=240, is_vegetarian=False, spice_level=3, prep_time=15),
        MenuItem(name='Spring Rolls', description='Crispy vegetable rolls', category='chinese', price=150, is_vegetarian=True, spice_level=1, prep_time=10),
        MenuItem(name='Mapo Tofu', description='Tofu in spicy sauce', category='chinese', price=220, is_vegetarian=True, spice_level=4, prep_time=12),
        MenuItem(name='Mongolian Beef', description='Beef with garlic sauce', category='chinese', price=280, is_vegetarian=False, spice_level=3, prep_time=15),
        MenuItem(name='Sweet and Sour Pork', description='Pork with sweet sauce', category='chinese', price=260, is_vegetarian=False, spice_level=2, prep_time=15),
        MenuItem(name='Szechuan Chicken', description='Spicy chicken dish', category='chinese', price=250, is_vegetarian=False, spice_level=4, prep_time=15),
        MenuItem(name='Dim Sum', description='Steamed dumplings', category='chinese', price=190, is_vegetarian=True, spice_level=1, prep_time=10),
        MenuItem(name='Fish with Black Bean Sauce', description='Fish in savory sauce', category='chinese', price=270, is_vegetarian=False, spice_level=2, prep_time=18),
        
        # Italian cuisine
        MenuItem(name='Spaghetti Carbonara', description='Pasta with creamy sauce', category='italian', price=240, is_vegetarian=False, spice_level=1, prep_time=15),
        MenuItem(name='Risotto', description='Creamy rice dish', category='italian', price=260, is_vegetarian=True, spice_level=1, prep_time=18),
        MenuItem(name='Lasagna', description='Layered pasta dish', category='italian', price=280, is_vegetarian=True, spice_level=1, prep_time=20),
        MenuItem(name='Fettuccine Alfredo', description='Pasta with Alfredo sauce', category='italian', price=250, is_vegetarian=True, spice_level=1, prep_time=15),
        MenuItem(name='Penne Arrabbiata', description='Spicy tomato pasta', category='italian', price=220, is_vegetarian=True, spice_level=3, prep_time=12),
        MenuItem(name='Ravioli', description='Stuffed pasta pockets', category='italian', price=270, is_vegetarian=True, spice_level=1, prep_time=15),
        MenuItem(name='Osso Buco', description='Braised veal shanks', category='italian', price=350, is_vegetarian=False, spice_level=1, prep_time=25),
        MenuItem(name='Minestrone Soup', description='Vegetable soup', category='italian', price=150, is_vegetarian=True, spice_level=1, prep_time=12),
        MenuItem(name='Focaccia Bread', description='Italian herb bread', category='italian', price=120, is_vegetarian=True, spice_level=1, prep_time=10),
        MenuItem(name='Tiramisu', description='Italian dessert', category='italian', price=180, is_vegetarian=True, spice_level=1, prep_time=5),
        
        # South Indian
        MenuItem(name='Masala Dosa', description='Spiced potato dosa', category='south_indian', price=140, is_vegetarian=True, spice_level=3, prep_time=12),
        MenuItem(name='Idli', description='Steamed rice cakes', category='south_indian', price=100, is_vegetarian=True, spice_level=1, prep_time=8),
        MenuItem(name='Uttapam', description='Soft rice pancake', category='south_indian', price=130, is_vegetarian=True, spice_level=2, prep_time=10),
        MenuItem(name='Sambar', description='Lentil vegetable stew', category='south_indian', price=120, is_vegetarian=True, spice_level=3, prep_time=15),
        MenuItem(name='Rasam', description='Spicy tamarind soup', category='south_indian', price=110, is_vegetarian=True, spice_level=3, prep_time=10),
        MenuItem(name='Appam', description='Coconut rice pancake', category='south_indian', price=150, is_vegetarian=True, spice_level=1, prep_time=12),
        MenuItem(name='Vada', description='Lentil fritters', category='south_indian', price=120, is_vegetarian=True, spice_level=2, prep_time=10),
        MenuItem(name='Gundum Metha', description='Sweet rice balls', category='south_indian', price=160, is_vegetarian=True, spice_level=1, prep_time=8),
        MenuItem(name='Puttu', description='Steamed cylindrical cake', category='south_indian', price=130, is_vegetarian=True, spice_level=1, prep_time=10),
        MenuItem(name='Payasam', description='Sweet pudding', category='south_indian', price=140, is_vegetarian=True, spice_level=1, prep_time=12),
        
        # North Indian
        MenuItem(name='Aloo Paratha', description='Potato stuffed bread', category='north_indian', price=120, is_vegetarian=True, spice_level=2, prep_time=12),
        MenuItem(name='Dal Makhani', description='Creamy lentil curry', category='north_indian', price=200, is_vegetarian=True, spice_level=2, prep_time=20),
        MenuItem(name='Naan', description='Flatbread', category='north_indian', price=80, is_vegetarian=True, spice_level=1, prep_time=8),
        MenuItem(name='Nihari', description='Slow-cooked meat stew', category='north_indian', price=250, is_vegetarian=False, spice_level=3, prep_time=25),
        MenuItem(name='Shahi Tukda', description='Royal bread pudding', category='north_indian', price=180, is_vegetarian=True, spice_level=1, prep_time=10),
        MenuItem(name='Kofta Curry', description='Meatballs in gravy', category='north_indian', price=240, is_vegetarian=False, spice_level=3, prep_time=18),
        MenuItem(name='Rajma Rice', description='Kidney beans with rice', category='north_indian', price=160, is_vegetarian=True, spice_level=2, prep_time=15),
        MenuItem(name='Puri Bhaji', description='Fried bread with potatoes', category='north_indian', price=130, is_vegetarian=True, spice_level=2, prep_time=12),
        MenuItem(name='Haleem', description='Slow-cooked meat and lentils', category='north_indian', price=220, is_vegetarian=False, spice_level=3, prep_time=20),
        MenuItem(name='Gajar Halwa', description='Carrot pudding', category='north_indian', price=150, is_vegetarian=True, spice_level=1, prep_time=10),
        
        # American
        MenuItem(name='Cheeseburger', description='Juicy burger with cheese', category='american', price=200, is_vegetarian=False, spice_level=1, prep_time=10),
        MenuItem(name='BBQ Ribs', description='Smoked ribs with sauce', category='american', price=320, is_vegetarian=False, spice_level=2, prep_time=25),
        MenuItem(name='Hot Dog', description='Classic American hot dog', category='american', price=120, is_vegetarian=False, spice_level=1, prep_time=5),
        MenuItem(name='Chicken Wings', description='Crispy chicken wings', category='american', price=240, is_vegetarian=False, spice_level=2, prep_time=12),
        MenuItem(name='Mac and Cheese', description='Creamy pasta dish', category='american', price=180, is_vegetarian=True, spice_level=1, prep_time=12),
        MenuItem(name='French Fries', description='Crispy fried potatoes', category='american', price=100, is_vegetarian=True, spice_level=1, prep_time=5),
        MenuItem(name='Meatloaf', description='Classic meatloaf dish', category='american', price=260, is_vegetarian=False, spice_level=1, prep_time=20),
        MenuItem(name='Chicken Fried Steak', description='Breaded and fried steak', category='american', price=280, is_vegetarian=False, spice_level=1, prep_time=15),
        MenuItem(name='Clam Chowder', description='Creamy seafood soup', category='american', price=200, is_vegetarian=False, spice_level=1, prep_time=12),
        MenuItem(name='Apple Pie', description='Classic American dessert', category='american', price=140, is_vegetarian=True, spice_level=1, prep_time=8),
    ]
    
    db.session.add_all(menu_items)
    db.session.commit()
    print(f'Seeded {len(menu_items)} menu items')