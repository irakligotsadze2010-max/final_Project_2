let cart = JSON.parse(localStorage.getItem('cart')) || [];

function updateCartCount() {
    const countElement = document.getElementById('cart-count');
    if(countElement) countElement.innerText = cart.length;
}

document.addEventListener('DOMContentLoaded', () => {
    updateCartCount();
});

