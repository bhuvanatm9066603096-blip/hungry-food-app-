from app import db
from datetime import datetime, timedelta

class Order(db.Model):
    __tablename__ = 'orders'
    
    id = db.Column(db.Integer, primary_key=True)
    order_number = db.Column(db.String(50), unique=True, nullable=False, index=True)
    
    # Customer info
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Delivery address
    delivery_name = db.Column(db.String(255), nullable=False)
    delivery_email = db.Column(db.String(255), nullable=False)
    delivery_phone = db.Column(db.String(20), nullable=False)
    delivery_address = db.Column(db.Text, nullable=False)
    delivery_city = db.Column(db.String(100), nullable=False)
    delivery_state = db.Column(db.String(100), nullable=False)
    delivery_postal_code = db.Column(db.String(20), nullable=False)
    
    # Order details
    subtotal = db.Column(db.Float, nullable=False)
    delivery_fee = db.Column(db.Float, default=50)
    tax = db.Column(db.Float, default=0)
    total_amount = db.Column(db.Float, nullable=False)
    
    # Status
    status = db.Column(db.String(50), default='pending')  # pending, confirmed, preparing, on_the_way, delivered, cancelled
    
    # Special instructions
    special_instructions = db.Column(db.Text)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    confirmed_at = db.Column(db.DateTime)
    delivered_at = db.Column(db.DateTime)
    estimated_delivery = db.Column(db.DateTime)  # 30 mins from order
    
    # Relationships
    items = db.relationship('OrderItem', backref='order', lazy='dynamic', cascade='all, delete-orphan')
    payment = db.relationship('Payment', backref='order', uselist=False, cascade='all, delete-orphan')
    
    def calculate_estimated_delivery(self):
        """Calculate estimated delivery time (30 minutes from order)"""
        self.estimated_delivery = self.created_at + timedelta(minutes=30)
    
    def to_dict(self):
        return {
            'id': self.id,
            'order_number': self.order_number,
            'user_id': self.user_id,
            'delivery_name': self.delivery_name,
            'delivery_email': self.delivery_email,
            'delivery_phone': self.delivery_phone,
            'delivery_address': self.delivery_address,
            'delivery_city': self.delivery_city,
            'delivery_state': self.delivery_state,
            'delivery_postal_code': self.delivery_postal_code,
            'subtotal': self.subtotal,
            'delivery_fee': self.delivery_fee,
            'tax': self.tax,
            'total_amount': self.total_amount,
            'status': self.status,
            'special_instructions': self.special_instructions,
            'items': [item.to_dict() for item in self.items],
            'created_at': self.created_at.isoformat(),
            'confirmed_at': self.confirmed_at.isoformat() if self.confirmed_at else None,
            'estimated_delivery': self.estimated_delivery.isoformat() if self.estimated_delivery else None,
            'payment': self.payment.to_dict() if self.payment else None
        }
    
    def __repr__(self):
        return f'<Order {self.order_number}>'


class OrderItem(db.Model):
    __tablename__ = 'order_items'
    
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('orders.id'), nullable=False)
    menu_item_id = db.Column(db.Integer, db.ForeignKey('menu_items.id'), nullable=False)
    
    # Item details at time of order
    item_name = db.Column(db.String(255), nullable=False)
    item_price = db.Column(db.Float, nullable=False)
    quantity = db.Column(db.Integer, nullable=False, default=1)
    subtotal = db.Column(db.Float, nullable=False)
    
    # Special requests
    special_requests = db.Column(db.Text)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'item_name': self.item_name,
            'item_price': self.item_price,
            'quantity': self.quantity,
            'subtotal': self.subtotal,
            'special_requests': self.special_requests,
            'menu_item_id': self.menu_item_id
        }
    
    def __repr__(self):
        return f'<OrderItem {self.item_name}>' 