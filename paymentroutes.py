from flask import Blueprint, request, jsonify
from extensions import db
from models import Payment, Order
from datetime import datetime
import uuid

bp = Blueprint('payments', __name__, url_prefix='/api/payments')

# Process payment
@bp.route('/process', methods=['POST'])
def process_payment():
    try:
        data = request.get_json()
        order_id = data.get('order_id')
        payment_method = data.get('payment_method')
        
        # Validate
        if not order_id or not payment_method:
            return jsonify({'success': False, 'message': 'Missing required fields'}), 400
        
        # Get order
        order = Order.query.get(order_id)
        if not order:
            return jsonify({'success': False, 'message': 'Order not found'}), 404
        
        # Check if payment already exists
        existing_payment = Payment.query.filter_by(order_id=order_id).first()
        if existing_payment:
            return jsonify({'success': False, 'message': 'Payment already processed for this order'}), 400
        
        valid_methods = ['card', 'upi', 'wallet', 'cod']
        if payment_method not in valid_methods:
            return jsonify({'success': False, 'message': 'Invalid payment method'}), 400
        
        # Create payment record
        payment = Payment(
            order_id=order_id,
            payment_method=payment_method,
            amount=order.total_amount,
            transaction_id=f'TXN-{uuid.uuid4().hex[:12].upper()}',
            reference_number=order.order_number
        )
        
        # For COD, mark as pending; for others, process normally
        if payment_method == 'cod':
            payment.payment_status = 'pending'
        else:
            # Simulate payment processing
            # In production, integrate with payment gateway (Razorpay, Stripe, etc.)
            payment.payment_status = 'completed'
            payment.paid_at = datetime.utcnow()
        
        db.session.add(payment)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Payment processed successfully',
            'payment': payment.to_dict()
        }), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500

# Get payment details
@bp.route('/<int:payment_id>', methods=['GET'])
def get_payment(payment_id):
    try:
        payment = Payment.query.get(payment_id)
        
        if not payment:
            return jsonify({'success': False, 'message': 'Payment not found'}), 404
        
        return jsonify({
            'success': True,
            'payment': payment.to_dict()
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# Get payment by order
@bp.route('/order/<int:order_id>', methods=['GET'])
def get_payment_by_order(order_id):
    try:
        payment = Payment.query.filter_by(order_id=order_id).first()
        
        if not payment:
            return jsonify({'success': False, 'message': 'Payment not found'}), 404
        
        return jsonify({
            'success': True,
            'payment': payment.to_dict()
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# Update payment status
@bp.route('/<int:payment_id>/status', methods=['PUT'])
def update_payment_status(payment_id):
    try:
        payment = Payment.query.get(payment_id)
        
        if not payment:
            return jsonify({'success': False, 'message': 'Payment not found'}), 404
        
        data = request.get_json()
        new_status = data.get('status')
        
        valid_statuses = ['pending', 'completed', 'failed', 'refunded']
        if new_status not in valid_statuses:
            return jsonify({'success': False, 'message': 'Invalid status'}), 400
        
        payment.payment_status = new_status
        
        if new_status == 'completed':
            payment.paid_at = datetime.utcnow()
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': f'Payment status updated to {new_status}',
            'payment': payment.to_dict()
        }), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500