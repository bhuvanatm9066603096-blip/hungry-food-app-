document.addEventListener('DOMContentLoaded', function() {
    calculateFinalTotal();
    setupCheckoutForm();
});

function calculateFinalTotal() {
    const cart = JSON.parse(localStorage.getItem('cart')) || [];
    let subtotal = 0;
    
    cart.forEach(item => {
        subtotal += item.price * item.quantity;
    });
    
    const delivery = 50;
    const tax = Math.round(subtotal * 0.05);
    const total = subtotal + delivery + tax;
    
    document.getElementById('final-total').textContent = total;
}

function setupCheckoutForm() {
    const form = document.getElementById('checkout-form');
    form.addEventListener('submit', function(e) {
        e.preventDefault();
        
        const formData = {
            fullName: document.querySelector('input[name="fullName"]').value,
            email: document.querySelector('input[name="email"]').value,
            phone: document.querySelector('input[name="phone"]').value,
            address: document.querySelector('input[name="address"]').value,
            city: document.querySelector('input[name="city"]').value,
            state: document.querySelector('input[name="state"]').value,
            postalCode: document.querySelector('input[name="postalCode"]').value,
            paymentMethod: document.querySelector('select[name="paymentMethod"]').value,
            items: JSON.parse(localStorage.getItem('cart')) || [],
            orderDate: new Date().toISOString()
        };
        
        // Save order
        let orders = JSON.parse(localStorage.getItem('orders')) || [];
        orders.push(formData);
        localStorage.setItem('orders', JSON.stringify(orders));
        
        // Clear cart
        localStorage.removeItem('cart');
        
        // Show success message
        alert(`Order placed successfully!\n\nOrder ID: ${Math.random().toString(36).substr(2, 9).toUpperCase()}\n\nWe will deliver your order within 30 minutes.`);
        
        // Redirect to home
        window.location.href = 'index.html';
    });
}