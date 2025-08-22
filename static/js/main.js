// Main JavaScript file for all pages
document.addEventListener('DOMContentLoaded', function() {
    console.log('Application initialized');
});

// Cart functionality
let cart = JSON.parse(localStorage.getItem('cart')) || [];

function updateCart() {
    localStorage.setItem('cart', JSON.stringify(cart));
}

function addToCart(gifId) {
    fetch(`/api/gif/${gifId}`)
        .then(response => response.json())
        .then(gif => {
            cart.push(gif);
            updateCart();
            alert(`Added ${gif.title} to cart!`);
        })
        .catch(error => {
            console.error('Error:', error);
            alert('Failed to add item to cart');
        });
}
