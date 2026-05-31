// Food items database
const foodData = {
    indian: [
        { id: 1, name: "Butter Chicken", price: 250, description: "Creamy tomato-based chicken curry", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffb74d' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23ff6b35' font-size='24' font-weight='bold'%3EButter Chicken%3C/text%3E%3C/svg%3E" },
        { id: 2, name: "Biryani", price: 300, description: "Fragrant rice with spiced meat", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffe082' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23ff6b35' font-size='24' font-weight='bold'%3EBiryani%3C/text%3E%3C/svg%3E" },
        { id: 3, name: "Palak Paneer", price: 200, description: "Cottage cheese in spinach gravy", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffb74d' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3EPalak Paneer%3C/text%3E%3C/svg%3E" },
        { id: 4, name: "Tandoori Chicken", price: 280, description: "Marinated grilled chicken", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3ETandoori Chicken%3C/text%3E%3C/svg%3E" },
        { id: 5, name: "Chole Bhature", price: 150, description: "Chickpeas with fried bread", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffe082' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23ff6b35' font-size='24' font-weight='bold'%3EChole Bhature%3C/text%3E%3C/svg%3E" },
        { id: 6, name: "Paneer Tikka", price: 220, description: "Cottage cheese kebabs", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffb74d' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23ff6b35' font-size='24' font-weight='bold'%3EPaneer Tikka%3C/text%3E%3C/svg%3E" },
        { id: 7, name: "Rogan Josh", price: 270, description: "Aromatic meat curry", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3ERogan Josh%3C/text%3E%3C/svg%3E" },
        { id: 8, name: "Dosa", price: 120, description: "Crispy rice pancake", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffe082' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23ff6b35' font-size='24' font-weight='bold'%3EDosa%3C/text%3E%3C/svg%3E" },
        { id: 9, name: "Lamb Kebab", price: 260, description: "Grilled lamb meat", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3ELamb Kebab%3C/text%3E%3C/svg%3E" },
        { id: 10, name: "Malai Kofta", price: 210, description: "Cottage cheese balls", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffb74d' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23ff6b35' font-size='24' font-weight='bold'%3EMalai Kofta%3C/text%3E%3C/svg%3E" }
    ],
    chinese: [
        { id: 11, name: "Fried Rice", price: 180, description: "Stir-fried rice with vegetables", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffd700' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3EFried Rice%3C/text%3E%3C/svg%3E" },
        { id: 12, name: "Chow Mein", price: 200, description: "Stir-fried noodles", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffb74d' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3EChow Mein%3C/text%3E%3C/svg%3E" },
        { id: 13, name: "Kung Pao Chicken", price: 240, description: "Chicken with peanuts", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3EKung Pao Chicken%3C/text%3E%3C/svg%3E" },
        { id: 14, name: "Spring Rolls", price: 150, description: "Crispy vegetable rolls", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffd700' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3ESpring Rolls%3C/text%3E%3C/svg%3E" },
        { id: 15, name: "Mapo Tofu", price: 220, description: "Tofu in spicy sauce", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3EMapo Tofu%3C/text%3E%3C/svg%3E" },
        { id: 16, name: "Mongolian Beef", price: 280, description: "Beef with garlic sauce", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3EMongolian Beef%3C/text%3E%3C/svg%3E" },
        { id: 17, name: "Sweet and Sour Pork", price: 260, description: "Pork with sweet sauce", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffb74d' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3ESweet and Sour%3C/text%3E%3C/svg%3E" },
        { id: 18, name: "Szechuan Chicken", price: 250, description: "Spicy chicken dish", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3ESzechuan%3C/text%3E%3C/svg%3E" },
        { id: 19, name: "Dim Sum", price: 190, description: "Steamed dumplings", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffd700' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3EDim Sum%3C/text%3E%3C/svg%3E" },
        { id: 20, name: "Fish with Black Bean Sauce", price: 270, description: "Fish in savory sauce", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffb74d' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3EFish%3C/text%3E%3C/svg%3E" }
    ],
    italian: [
        { id: 21, name: "Spaghetti Carbonara", price: 240, description: "Pasta with creamy sauce", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffe082' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23ff6b35' font-size='24' font-weight='bold'%3ECarbonara%3C/text%3E%3C/svg%3E" },
        { id: 22, name: "Risotto", price: 260, description: "Creamy rice dish", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffd700' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3ERisotto%3C/text%3E%3C/svg%3E" },
        { id: 23, name: "Lasagna", price: 280, description: "Layered pasta dish", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3ELasagna%3C/text%3E%3C/svg%3E" },
        { id: 24, name: "Fettuccine Alfredo", price: 250, description: "Pasta with Alfredo sauce", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffe082' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3EAlfredo%3C/text%3E%3C/svg%3E" },
        { id: 25, name: "Penne Arrabbiata", price: 220, description: "Spicy tomato pasta", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3EArrabbiata%3C/text%3E%3C/svg%3E" },
        { id: 26, name: "Ravioli", price: 270, description: "Stuffed pasta pockets", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffb74d' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3ERavioli%3C/text%3E%3C/svg%3E" },
        { id: 27, name: "Osso Buco", price: 350, description: "Braised veal shanks", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3EOsso Buco%3C/text%3E%3C/svg%3E" },
        { id: 28, name: "Minestrone Soup", price: 150, description: "Vegetable soup", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffd700' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3EMinestrone%3C/text%3E%3C/svg%3E" },
        { id: 29, name: "Focaccia Bread", price: 120, description: "Italian herb bread", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffb74d' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3EFocaccia%3C/text%3E%3C/svg%3E" },
        { id: 30, name: "Tiramisu", price: 180, description: "Italian dessert", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3ETiramisu%3C/text%3E%3C/svg%3E" }
    ],
    "south-indian": [
        { id: 31, name: "Masala Dosa", price: 140, description: "Spiced potato dosa", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffe082' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23ff6b35' font-size='24' font-weight='bold'%3EMasala Dosa%3C/text%3E%3C/svg%3E" },
        { id: 32, name: "Idli", price: 100, description: "Steamed rice cakes", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffb74d' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3EIdli%3C/text%3E%3C/svg%3E" },
        { id: 33, name: "Uttapam", price: 130, description: "Soft rice pancake", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffd700' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3EUttapam%3C/text%3E%3C/svg%3E" },
        { id: 34, name: "Sambar", price: 120, description: "Lentil vegetable stew", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3ESambar%3C/text%3E%3C/svg%3E" },
        { id: 35, name: "Rasam", price: 110, description: "Spicy tamarind soup", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3ERasam%3C/text%3E%3C/svg%3E" },
        { id: 36, name: "Appam", price: 150, description: "Coconut rice pancake", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffe082' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3EAppam%3C/text%3E%3C/svg%3E" },
        { id: 37, name: "Vada", price: 120, description: "Lentil fritters", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffb74d' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3EVada%3C/text%3E%3C/svg%3E" },
        { id: 38, name: "Gundum Metha", price: 160, description: "Sweet rice balls", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffd700' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3EMetha%3C/text%3E%3C/svg%3E" },
        { id: 39, name: "Puttu", price: 130, description: "Steamed cylindrical cake", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffb74d' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3EPuttu%3C/text%3E%3C/svg%3E" },
        { id: 40, name: "Payasam", price: 140, description: "Sweet pudding", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3EPayasam%3C/text%3E%3C/svg%3E" }
    ],
    "north-indian": [
        { id: 41, name: "Aloo Paratha", price: 120, description: "Potato stuffed bread", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffb74d' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23ff6b35' font-size='24' font-weight='bold'%3EAloo Paratha%3C/text%3E%3C/svg%3E" },
        { id: 42, name: "Dal Makhani", price: 200, description: "Creamy lentil curry", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3EDal Makhani%3C/text%3E%3C/svg%3E" },
        { id: 43, name: "Naan", price: 80, description: "Flatbread", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffe082' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3ENaan%3C/text%3E%3C/svg%3E" },
        { id: 44, name: "Nihari", price: 250, description: "Slow-cooked meat stew", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3ENihari%3C/text%3E%3C/svg%3E" },
        { id: 45, name: "Shahi Tukda", price: 180, description: "Royal bread pudding", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffd700' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3EShahi Tukda%3C/text%3E%3C/svg%3E" },
        { id: 46, name: "Kofta Curry", price: 240, description: "Meatballs in gravy", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3EKofta Curry%3C/text%3E%3C/svg%3E" },
        { id: 47, name: "Rajma Rice", price: 160, description: "Kidney beans with rice", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffd700' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3ERajma Rice%3C/text%3E%3C/svg%3E" },
        { id: 48, name: "Puri Bhaji", price: 130, description: "Fried bread with potatoes", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffb74d' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3EPuri Bhaji%3C/text%3E%3C/svg%3E" },
        { id: 49, name: "Haleem", price: 220, description: "Slow-cooked meat and lentils", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3EHaleem%3C/text%3E%3C/svg%3E" },
        { id: 50, name: "Gajar Halwa", price: 150, description: "Carrot pudding", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffd700' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3EGajar Halwa%3C/text%3E%3C/svg%3E" }
    ],
    american: [
        { id: 51, name: "Cheeseburger", price: 200, description: "Juicy burger with cheese", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3ECheeseBurger%3C/text%3E%3C/svg%3E" },
        { id: 52, name: "BBQ Ribs", price: 320, description: "Smoked ribs with sauce", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3EBBQ Ribs%3C/text%3E%3C/svg%3E" },
        { id: 53, name: "Hot Dog", price: 120, description: "Classic American hot dog", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffb74d' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3EHot Dog%3C/text%3E%3C/svg%3E" },
        { id: 54, name: "Chicken Wings", price: 240, description: "Crispy chicken wings", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3EChicken Wings%3C/text%3E%3C/svg%3E" },
        { id: 55, name: "Mac and Cheese", price: 180, description: "Creamy pasta dish", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffe082' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3EMac & Cheese%3C/text%3E%3C/svg%3E" },
        { id: 56, name: "French Fries", price: 100, description: "Crispy fried potatoes", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffd700' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3EFrench Fries%3C/text%3E%3C/svg%3E" },
        { id: 57, name: "Meatloaf", price: 260, description: "Classic meatloaf dish", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3EMeatloaf%3C/text%3E%3C/svg%3E" },
        { id: 58, name: "Chicken Fried Steak", price: 280, description: "Breaded and fried steak", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ff6b35' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23fff' font-size='24' font-weight='bold'%3EChicken Fried Steak%3C/text%3E%3C/svg%3E" },
        { id: 59, name: "Clam Chowder", price: 200, description: "Creamy seafood soup", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffb74d' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3EClam Chowder%3C/text%3E%3C/svg%3E" },
        { id: 60, name: "Apple Pie", price: 140, description: "Classic American dessert", image: "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='200'%3E%3Crect fill='%23ffd700' width='300' height='200'/%3E%3Ctext x='50%' y='50%' text-anchor='middle' dy='.3em' fill='%23333' font-size='24' font-weight='bold'%3EApple Pie%3C/text%3E%3C/svg%3E" }
    ]
};

let currentCategory = 'indian';

// Initialize dashboard
document.addEventListener('DOMContentLoaded', function() {
    displayFoodItems(currentCategory);
    updateCartCount();
    setupCategoryButtons();
});

// Setup category buttons
function setupCategoryButtons() {
    document.querySelectorAll('.category-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            document.querySelectorAll('.category-btn').forEach(b => b.classList.remove('active'));
            this.classList.add('active');
            currentCategory = this.dataset.category;
            displayFoodItems(currentCategory);
        });
    });
}

// Display food items
function displayFoodItems(category) {
    const grid = document.getElementById('food-grid');
    grid.innerHTML = '';
    
    foodData[category].forEach(food => {
        const card = document.createElement('div');
        card.className = 'food-card';
        card.innerHTML = `
            <img src="${food.image}" alt="${food.name}" class="food-image">
            <div class="food-info">
                <div class="food-name">${food.name}</div>
                <div class="food-description">${food.description}</div>
                <div class="food-price">₹${food.price}</div>
                <div class="food-actions">
                    <button class="btn-add-cart" onclick="addToCart(${food.id}, '${food.name}', ${food.price})">Add to Cart</button>
                    <button class="btn-buy-now" onclick="buyNow(${food.id}, '${food.name}', ${food.price})">Buy Now</button>
                </div>
            </div>
        `;
        grid.appendChild(card);
    });
}

// Add to cart
function addToCart(id, name, price) {
    let cart = JSON.parse(localStorage.getItem('cart')) || [];
    const existingItem = cart.find(item => item.id === id);
    
    if (existingItem) {
        existingItem.quantity += 1;
    } else {
        cart.push({ id, name, price, quantity: 1 });
    }
    
    localStorage.setItem('cart', JSON.stringify(cart));
    updateCartCount();
    alert(`${name} added to cart!`);
}

// Buy now - redirect to checkout with single item
function buyNow(id, name, price) {
    let cart = JSON.parse(localStorage.getItem('cart')) || [];
    cart = [{ id, name, price, quantity: 1 }];
    localStorage.setItem('cart', JSON.stringify(cart));
    window.location.href = 'checkout.html';
}

// Update cart count
function updateCartCount() {
    const cart = JSON.parse(localStorage.getItem('cart')) || [];
    document.querySelectorAll('#cart-count').forEach(el => {
        el.textContent = cart.length;
    });
}