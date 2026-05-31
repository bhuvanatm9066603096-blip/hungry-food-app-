from flask import Blueprint, request, jsonify
from extensions import db
from models import Order, OrderItem, Cart, CartItem, User, Payment
from datetime import datetime
import uuid

bp = Blueprint('orders', __name__, url_prefix='/api/orders')

# Create order
@bp.route('/', methods=['POST'])
def create_order():
    try:
        data = request.get_json()
        user_id = data.get('user_id')
        
        # Validate user
        user = User.query.get(user_id)
        if not user:
            return jsonify({'success': False, 'message': 'User not found'}), 404
        
        # Validate required fields
        required_fields = ['delivery_name', 'delivery_email', 'delivery_phone', 
                          'delivery_address', 'delivery_city', 'delivery_state', 
                          'delivery_postal_code']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'success': False, 'message': f'{field} is required'}), 400
        
        # Get cart
        cart = Cart.query.filter_by(user_id=user_id).first()
        if not cart or len(cart.items.all()) == 0:
            return jsonify({'success': False, 'message': 'Cart is empty'}), 400
        
        # Calculate totals
        subtotal = cart.get_total()
        delivery_fee = 50
        tax = round(subtotal * 0.05, 2)
        total_amount = subtotal + delivery_fee + tax
        
        # Create order
        order = Order(
            order_number=f'HUNGRY-{uuid.uuid4().hex[:8].upper()}',
            user_id=user_id,
            delivery_name=data['delivery_name'],
            delivery_email=data['delivery_email'],
            delivery_phone=data['delivery_phone'],
            delivery_address=data['delivery_address'],
            delivery_city=data['delivery_city'],
            delivery_state=data['delivery_state'],
            delivery_postal_code=data['delivery_postal_code'],
            subtotal=subtotal,
            delivery_fee=delivery_fee,
            tax=tax,
            total_amount=total_amount,
            special_instructions=data.get('special_instructions', '')
        )
        order.calculate_estimated_delivery()
        
        db.session.add(order)
        db.session.flush()
        
        # Add order items from cart
        for cart_item in cart.items:
            order_item = OrderItem(
                order_id=order.id,
                menu_item_id=cart_item.menu_item_id,
                item_name=cart_item.menu_item.name,
                item_price=cart_item.menu_item.price,
                quantity=cart_item.quantity,
                subtotal=cart_item.get_subtotal(),
                special_requests=cart_item.special_requests
            )
            db.session.add(order_item)
        
        db.session.commit()
        
        # Clear cart
        CartItem.query.filter_by(cart_id=cart.id).delete()
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Order created successfully',
            'order': order.to_dict()
        }), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500

# Get user orders
@bp.route('/user/<int:user_id>', methods=['GET'])
def get_user_orders(user_id):
    try:
        user = User.query.get(user_id)
        if not user:
            return jsonify({'success': False, 'message': 'User not found'}), 404
        
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        orders = Order.query.filter_by(user_id=user_id).order_by(
            Order.created_at.desc()
        ).paginate(page=page, per_page=per_page)
        
        return jsonify({
            'success': True,
            'orders': [order.to_dict() for order in orders.items],
            'total': orders.total,
            'pages': orders.pages,
            'current_page': page
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# Get order details
@bp.route('/<int:order_id>', methods=['GET'])
def get_order(order_id):
    try:
        order = Order.query.get(order_id)
        
        if not order:
            return jsonify({'success': False, 'message': 'Order not found'}), 404
        
        return jsonify({
            'success': True,
            'order': order.to_dict()
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# Get order by order number
@bp.route('/number/<order_number>', methods=['GET'])
def get_order_by_number(order_number):
    try:
        order = Order.query.filter_by(order_number=order_number).first()
        
        if not order:
            return jsonify({'success': False, 'message': 'Order not found'}), 404
        
        return jsonify({
            'success': True,
            'order': order.to_dict()
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# Update order status
@bp.route('/<int:order_id>/status', methods=['PUT'])
def update_order_status(order_id):
    try:
        order = Order.query.get(order_id)
        
        if not order:
            return jsonify({'success': False, 'message': 'Order not found'}), 404
        
        data = request.get_json()
        new_status = data.get('status')
        
        valid_statuses = ['pending', 'confirmed', 'preparing', 'on_the_way', 'delivered', 'cancelled']
        if new_status not in valid_statuses:
            return jsonify({'success': False, 'message': 'Invalid status'}), 400
        
        order.status = new_status
        
        if new_status == 'confirmed':
            order.confirmed_at = datetime.utcnow()
        elif new_status == 'delivered':
            order.delivered_at = datetime.utcnow()
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': f'Order status updated to {new_status}',
            'order': order.to_dict()
        }), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500

# Cancel order
@bp.route('/<int:order_id>/cancel', methods=['POST'])
def cancel_order(order_id):
    try:
        order = Order.query.get(order_id)
        
        if not order:
            return jsonify({'success': False, 'message': 'Order not found'}), 404
        
        if order.status in ['delivered', 'cancelled']:
            return jsonify({'success': False, 'message': f'Cannot cancel order with status {order.status}'}), 400
        
        order.status = 'cancelled'
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Order cancelled successfully',
            'order': order.to_dict()
        }), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500