from app import db
from datetime import datetime

class Payment(db.Model):
    __tablename__ = 'payments'
    
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('orders.id'), nullable=False, unique=True)
    
    # Payment details
    payment_method = db.Column(db.String(50), nullable=False)  # card, upi, wallet, cod
    payment_status = db.Column(db.String(50), default='pending')  # pending, completed, failed, refunded
    
    # Amount
    amount = db.Column(db.Float, nullable=False)
    currency = db.Column(db.String(3), default='INR')
    
    # Transaction details
    transaction_id = db.Column(db.String(255), unique=True)
    reference_number = db.Column(db.String(255))
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    paid_at = db.Column(db.DateTime)
    
    # Notes
    notes = db.Column(db.Text)
    
    def to_dict(self):
        return {
            'id': self.id,
            'order_id': self.order_id,
            'payment_method': self.payment_method,
            'payment_status': self.payment_status,
            'amount': self.amount,
            'currency': self.currency,
            'transaction_id': self.transaction_id,
            'reference_number': self.reference_number,
            'created_at': self.created_at.isoformat(),
            'paid_at': self.paid_at.isoformat() if self.paid_at else None
        }
    
    def __repr__(self):
        return f'<Payment {self.transaction_id}>'