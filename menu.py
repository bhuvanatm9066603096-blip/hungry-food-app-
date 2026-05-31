from app import db
from datetime import datetime

class MenuItem(db.Model):
    __tablename__ = 'menu_items'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    category = db.Column(db.String(50), nullable=False, index=True)  # indian, chinese, italian, south_indian, north_indian, american
    price = db.Column(db.Float, nullable=False)
    
    # Image
    image_url = db.Column(db.String(500))
    image_data = db.Column(db.LargeBinary)  # For storing image as blob
    
    # Availability
    is_available = db.Column(db.Boolean, default=True)
    is_vegetarian = db.Column(db.Boolean, default=False)
    is_vegan = db.Column(db.Boolean, default=False)
    is_spicy = db.Column(db.Boolean, default=False)
    spice_level = db.Column(db.Integer, default=1)  # 1-5 scale
    
    # Metadata
    calories = db.Column(db.Integer)  # Optional
    prep_time = db.Column(db.Integer)  # in minutes
    rating = db.Column(db.Float, default=4.5)
    reviews_count = db.Column(db.Integer, default=0)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    order_items = db.relationship('OrderItem', backref='menu_item', lazy='dynamic')
    cart_items = db.relationship('CartItem', backref='menu_item', lazy='dynamic')
    
    def to_dict(self, include_image=False):
        data = {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'category': self.category,
            'price': self.price,
            'image_url': self.image_url,
            'is_available': self.is_available,
            'is_vegetarian': self.is_vegetarian,
            'is_vegan': self.is_vegan,
            'is_spicy': self.is_spicy,
            'spice_level': self.spice_level,
            'calories': self.calories,
            'prep_time': self.prep_time,
            'rating': self.rating,
            'reviews_count': self.reviews_count,
            'created_at': self.created_at.isoformat()
        }
        if include_image and self.image_data:
            import base64
            data['image_data'] = base64.b64encode(self.image_data).decode('utf-8')
        return data
    
    def __repr__(self):
        return f'<MenuItem {self.name}>' 