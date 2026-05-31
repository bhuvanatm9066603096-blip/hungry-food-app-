from flask import Blueprint, request, jsonify
from extensions import db
from models import MenuItem

bp = Blueprint('menu', __name__, url_prefix='/api/menu')

# Get all menu items
@bp.route('/items', methods=['GET'])
def get_all_items():
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        category = request.args.get('category', None)
        
        query = MenuItem.query
        
        # Filter by category
        if category:
            query = query.filter_by(category=category)
        
        # Filter by availability
        query = query.filter_by(is_available=True)
        
        # Paginate
        items = query.paginate(page=page, per_page=per_page)
        
        return jsonify({
            'success': True,
            'items': [item.to_dict() for item in items.items],
            'total': items.total,
            'pages': items.pages,
            'current_page': page
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# Get items by category
@bp.route('/category/<category>', methods=['GET'])
def get_by_category(category):
    try:
        valid_categories = ['indian', 'chinese', 'italian', 'south_indian', 'north_indian', 'american']
        
        if category not in valid_categories:
            return jsonify({'success': False, 'message': 'Invalid category'}), 400
        
        items = MenuItem.query.filter_by(category=category, is_available=True).all()
        
        return jsonify({
            'success': True,
            'category': category,
            'items': [item.to_dict() for item in items],
            'count': len(items)
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# Get single item
@bp.route('/items/<int:item_id>', methods=['GET'])
def get_item(item_id):
    try:
        item = MenuItem.query.get(item_id)
        
        if not item:
            return jsonify({'success': False, 'message': 'Item not found'}), 404
        
        return jsonify({
            'success': True,
            'item': item.to_dict()
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# Search menu items
@bp.route('/search', methods=['GET'])
def search():
    try:
        query = request.args.get('q', '', type=str)
        
        if len(query) < 2:
            return jsonify({'success': False, 'message': 'Search query too short'}), 400
        
        items = MenuItem.query.filter(
            (MenuItem.name.ilike(f'%{query}%')) |
            (MenuItem.description.ilike(f'%{query}%'))
        ).filter_by(is_available=True).all()
        
        return jsonify({
            'success': True,
            'query': query,
            'items': [item.to_dict() for item in items],
            'count': len(items)
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# Get categories
@bp.route('/categories', methods=['GET'])
def get_categories():
    try:
        categories = [
            {'name': 'Indian', 'value': 'indian', 'emoji': '🇮🇳'},
            {'name': 'Chinese', 'value': 'chinese', 'emoji': '🇨🇳'},
            {'name': 'Italian', 'value': 'italian', 'emoji': '🇮🇹'},
            {'name': 'South Indian', 'value': 'south_indian', 'emoji': '🥘'},
            {'name': 'North Indian', 'value': 'north_indian', 'emoji': '🍖'},
            {'name': 'American', 'value': 'american', 'emoji': '🇺🇸'}
        ]
        
        return jsonify({
            'success': True,
            'categories': categories
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500