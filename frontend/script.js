const API_URL = "https://p52-fs-wise-quote-app.onrender.com";

const quoteText = document.getElementById('quoteText');
const quoteAuthor = document.getElementById('quoteAuthor');
const nextQuoteBtn = document.getElementById('nextQuoteBtn');
const errorMessage = document.getElementById('errorMessage');

async function fetchQuote() {
    try {
        errorMessage.classList.remove('show');
        
        const response = await fetch(`${API_URL}/quote`);
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        
        quoteText.textContent = data.text;
        quoteAuthor.textContent = `- ${data.author}`;
        
        quoteText.style.animation = 'none';
        quoteAuthor.style.animation = 'none';
        
        setTimeout(() => {
            quoteText.style.animation = 'fadeIn 0.5s ease-in';
            quoteAuthor.style.animation = 'fadeIn 0.5s ease-in 0.2s both';
        }, 10);
        
    } catch (error) {
        console.error('Error fetching quote:', error);
        errorMessage.classList.add('show');
        
        setTimeout(() => {
            errorMessage.classList.remove('show');
        }, 5000);
    }
}

nextQuoteBtn.addEventListener('click', fetchQuote);

document.addEventListener('DOMContentLoaded', fetchQuote);

const style = document.createElement('style');
style.textContent = `
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
`;
document.head.appendChild(style);
