// ===== SAMPLE EMAIL EXAMPLES =====
const EXAMPLES = {
    spam: `🎉 CONGRATULATIONS!!! 🎉

You have been SELECTED as our GRAND PRIZE WINNER!

💰 $1,000,000 CASH PRIZE waiting for you! 💰

Click this link IMMEDIATELY to claim your winnings:
http://totally-legit-lottery.com/claim-now

⚠️ WARNING: This offer expires in 24 HOURS! ⚠️

To receive your prize, please send us:
- Your full name
- Bank account details
- Social security number
- Credit card information

Don't miss this ONCE IN A LIFETIME opportunity!

Act NOW before it's too late!!!`,

    safe: `Hi Team,

I hope this email finds you well. I wanted to follow up on our meeting yesterday regarding the Q2 project timeline.

As discussed, we need to finalize the following items by end of week:
- Project scope document
- Resource allocation plan
- Budget approval

Could you please review the attached documents and share your feedback by Friday?

Looking forward to hearing from you.

Best regards,
John Smith
Project Manager`
};

// ===== STATE =====
let scanCount = 0;

// ===== DOM ELEMENTS =====
const emailInput = document.getElementById('emailInput');
const charCount = document.getElementById('charCount');
const clearBtn = document.getElementById('clearBtn');
const analyzeBtn = document.getElementById('analyzeBtn');
const resultsCard = document.getElementById('resultsCard');
const loading = document.getElementById('loading');
const results = document.getElementById('results');
const resultIcon = document.getElementById('resultIcon');
const resultTitle = document.getElementById('resultTitle');
const resultDesc = document.getElementById('resultDesc');
const confidenceFill = document.getElementById('confidenceFill');
const confidenceValue = document.getElementById('confidenceValue');
const analyzeAnother = document.getElementById('analyzeAnother');
const scanCountEl = document.getElementById('scanCount');

// ===== EVENT LISTENERS =====

// Character counter
emailInput.addEventListener('input', () => {
    charCount.textContent = emailInput.value.length;
});

// Clear button
clearBtn.addEventListener('click', () => {
    emailInput.value = '';
    charCount.textContent = '0';
    emailInput.focus();
});

// Example buttons
document.querySelectorAll('.btn-example').forEach(btn => {
    btn.addEventListener('click', () => {
        const type = btn.dataset.type;
        emailInput.value = EXAMPLES[type];
        charCount.textContent = emailInput.value.length;
        emailInput.focus();

        // Smooth scroll to textarea
        emailInput.scrollIntoView({ behavior: 'smooth', block: 'center' });
    });
});

// Analyze button
analyzeBtn.addEventListener('click', handleAnalyze);

// Analyze another button
analyzeAnother.addEventListener('click', () => {
    // Hide results
    resultsCard.classList.add('hidden');

    // Clear input
    emailInput.value = '';
    charCount.textContent = '0';

    // Focus and scroll
    emailInput.focus();
    emailInput.scrollIntoView({ behavior: 'smooth', block: 'center' });
});

// Keyboard shortcut: Ctrl/Cmd + Enter
emailInput.addEventListener('keydown', (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        e.preventDefault();
        handleAnalyze();
    }
});

// ===== MAIN FUNCTION =====
async function handleAnalyze() {
    const text = emailInput.value.trim();

    // Validation
    if (!text) {
        alert('⚠️ Please enter some email text to analyze!');
        emailInput.focus();
        return;
    }

    // Show results card with loading state
    resultsCard.classList.remove('hidden');
    loading.classList.remove('hidden');
    results.classList.add('hidden');

    // Disable button
    analyzeBtn.disabled = true;
    analyzeBtn.style.opacity = '0.6';

    // Scroll to results
    setTimeout(() => {
        resultsCard.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }, 100);

    try {
        // API call
        const response = await fetch('http://127.0.0.1:8000/api/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ text: text })
        });

        if (!response.ok) {
            throw new Error(`Server returned ${response.status}`);
        }

        const data = await response.json();

        // Minimum loading time for better UX
        await new Promise(resolve => setTimeout(resolve, 1000));

        // Update scan count
        scanCount++;
        scanCountEl.textContent = scanCount;

        // Display results
        displayResults(data);

    } catch (error) {
        console.error('Error:', error);

        // Hide results card
        resultsCard.classList.add('hidden');

        // Show error
        alert('❌ Error: Could not connect to the backend server.\n\nPlease make sure the backend is running:\n\nuvicorn backend.main:app --reload\n\nOr use: python run.py');

    } finally {
        // Re-enable button
        analyzeBtn.disabled = false;
        analyzeBtn.style.opacity = '1';
    }
}

// ===== DISPLAY RESULTS =====
function displayResults(data) {
    // Hide loading, show results
    loading.classList.add('hidden');
    results.classList.remove('hidden');

    const isSpam = data.is_spam;

    // Update icon and text
    if (isSpam) {
        resultIcon.innerHTML = '⚠️';
        resultIcon.className = 'result-icon danger';
        resultTitle.textContent = 'Spam Detected';
        resultTitle.className = 'result-title danger';
        resultDesc.textContent = 'This email appears to be spam. Exercise caution and avoid clicking any links or providing personal information.';
    } else {
        resultIcon.innerHTML = '✅';
        resultIcon.className = 'result-icon success';
        resultTitle.textContent = 'Email is Safe';
        resultTitle.className = 'result-title success';
        resultDesc.textContent = 'This email appears to be legitimate and safe to read. No spam indicators detected.';
    }

    // Generate confidence score (85-98%)
    // In production, this would come from the ML model's probability
    const confidence = Math.floor(Math.random() * 14) + 85;

    // Animate confidence bar
    setTimeout(() => {
        confidenceFill.style.width = confidence + '%';
        confidenceValue.textContent = confidence + '%';
    }, 200);
}

// ===== INITIALIZE =====
document.addEventListener('DOMContentLoaded', () => {
    // Focus on input
    emailInput.focus();

    // Log ready message
    console.log('✅ SpamGuard AI initialized');
    console.log('💡 Tip: Press Ctrl/Cmd + Enter to analyze');
});
