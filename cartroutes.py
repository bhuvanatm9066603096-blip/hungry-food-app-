from flask import Blueprint, request, jsonify
from extensions import db
from models import Cart, CartItem, MenuItem, User

bp = Blueprint('cart', __name__, url_prefix='/api/cart')

# Get cart
@bp.route('/user/<int:user_id>', methods=['GET'])
def get_cart(user_id):
    try:
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'success': False, 'message': 'User not found'}), 404
        
        # Get or create cart
        cart = Cart.query.filter_by(user_id=user_id).first()
        
        if not cart:
            cart = Cart(user_id=user_id)
            db.session.add(cart)
            db.session.commit()
        
        return jsonify({
            'success': True,
            'cart': cart.to_dict()
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# Add item to cart
@bp.route('/user/<int:user_id>/items', methods=['POST'])
def add_to_cart(user_id):
    try:
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'success': False, 'message': 'User not found'}), 404
        
        data = request.get_json()
        menu_item_id = data.get('menu_item_id')
        quantity = data.get('quantity', 1)
        special_requests = data.get('special_requests', '')
        
        # Validate
        if not menu_item_id or quantity < 1:
            return jsonify({'success': False, 'message': 'Invalid item or quantity'}), 400
        
        # Check if menu item exists
        menu_item = MenuItem.query.get(menu_item_id)
        if not menu_item:
            return jsonify({'success': False, 'message': 'Menu item not found'}), 404
        
        # Get or create cart
        cart = Cart.query.filter_by(user_id=user_id).first()
        if not cart:
            cart = Cart(user_id=user_id)
            db.session.add(cart)
            db.session.flush()
        
        # Check if item already in cart
        cart_item = CartItem.query.filter_by(
            cart_id=cart.id,
            menu_item_id=menu_item_id
        ).first()
        
        if cart_item:
            # Update quantity
            cart_item.quantity += quantity
        else:
            # Add new item
            cart_item = CartItem(
                cart_id=cart.id,
                menu_item_id=menu_item_id,
                quantity=quantity,
                special_requests=special_requests
            )
            db.session.add(cart_item)
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Item added to cart',
            'cart': cart.to_dict()
        }), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500

# Update cart item
@bp.route('/items/<int:item_id>', methods=['PUT'])
def update_cart_item(item_id):
    try:
        cart_item = CartItem.query.get(item_id)
        
        if not cart_item:
            return jsonify({'success': False, 'message': 'Cart item not found'}), 404
        
        data = request.get_json()
        
        if 'quantity' in data:
            quantity = data['quantity']
            if quantity < 1:
                return jsonify({'success': False, 'message': 'Quantity must be at least 1'}), 400
            cart_item.quantity = quantity
        
        if 'special_requests' in data:
            cart_item.special_requests = data['special_requests']
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Cart item updated',
            'cart_item': cart_item.to_dict()
        }), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500

# Remove item from cart
@bp.route('/items/<int:item_id>', methods=['DELETE'])
def remove_from_cart(item_id):
    try:
        cart_item = CartItem.query.get(item_id)
        
        if not cart_item:
            return jsonify({'success': False, 'message': 'Cart item not found'}), 404
        
        cart = cart_item.cart
        db.session.delete(cart_item)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Item removed from cart',
            'cart': cart.to_dict()
        }), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500

# Clear cart
@bp.route('/user/<int:user_id>', methods=['DELETE'])
def clear_cart(user_id):
    try:
        cart = Cart.query.filter_by(user_id=user_id).first()
        
        if not cart:
            return jsonify({'success': False, 'message': 'Cart not found'}), 404
        
        # Delete all items
        CartItem.query.filter_by(cart_id=cart.id).delete()
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Cart cleared',
            'cart': cart.to_dict()
        }), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500