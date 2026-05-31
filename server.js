const express = require('express');
const cors = require('cors');
const dotenv = require('dotenv');
const path = require('path');

dotenv.config();

const app = express();

// Middleware
app.use(cors());
app.use(express.json());
app.use(express.static('frontend'));
app.use('/uploads', express.static('uploads'));

// Routes
app.get('/', (req, res) => {
    res.sendFile(path.join(__dirname, 'frontend', 'index.html'));
});

// API Routes
app.get('/api/health', (req, res) => {
    res.json({ status: 'Server is running' });
});

// Orders endpoint
app.post('/api/orders', (req, res) => {
    const { fullName, email, phone, address, city, state, postalCode, paymentMethod, items } = req.body;
    
    // Validate request
    if (!fullName || !email || !phone || !address) {
        return res.status(400).json({ error: 'Missing required fields' });
    }
    
    // Generate order ID
    const orderId = Math.random().toString(36).substr(2, 9).toUpperCase();
    
    // Create order object
    const order = {
        orderId,
        customer: {
            fullName,
            email,
            phone,
            address,
            city,
            state,
            postalCode
        },
        items,
        paymentMethod,
        orderDate: new Date(),
        status: 'confirmed'
    };
    
    // In production, save to database
    console.log('Order created:', order);
    
    res.json({
        success: true,
        message: 'Order placed successfully',
        orderId,
        estimatedDelivery: '30 minutes'
    });
});

// Start server
const PORT = process.env.PORT || 5000;
app.listen(PORT, () => {
    console.log(`🚀 HUNGRY Server running on http://localhost:${PORT}`);
});