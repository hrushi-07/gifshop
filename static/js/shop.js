// Shop page specific JavaScript
document.addEventListener('DOMContentLoaded', function() {
    loadGifs();
});

function loadGifs() {
    fetch('/api/gifs')
        .then(response => response.json())
        .then(gifs => {
            const container = document.getElementById('gif-container');
            if (!container) return;

            gifs.forEach(gif => {
                const card = createGifCard(gif);
                container.appendChild(card);
            });
        })
        .catch(error => {
            console.error('Error loading GIFs:', error);
        });
}

function createGifCard(gif) {
    const card = document.createElement('div');
    card.className = 'gif-card';
    card.innerHTML = `
        <img src="/static/images/${gif.image}" alt="${gif.title}">
        <h3>${gif.title}</h3>
        <p class="price">$${gif.price.toFixed(2)}</p>
        <button class="buy-button" onclick="addToCart(${gif.id})">Add to Cart</button>
    `;
    return card;
}
