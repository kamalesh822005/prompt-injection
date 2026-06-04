// ========================================
// RedShield - JavaScript Logic
// ========================================

const promptInput = document.getElementById('promptInput');
const charCount = document.getElementById('charCount');
const analyzeBtn = document.getElementById('analyzeBtn');
const clearBtn = document.getElementById('clearBtn');
const resultCard = document.getElementById('resultCard');
const loadingSpinner = document.getElementById('loadingSpinner');
const errorMessage = document.getElementById('errorMessage');
const statusDot = document.getElementById('statusDot');
const statusText = document.getElementById('statusText');
const exampleBtns = document.querySelectorAll('.example-btn');

// ========================================
// Character Counter
// ========================================

promptInput.addEventListener('input', () => {
    charCount.textContent = promptInput.value.length;
});

// ========================================
// Clear Button
// ========================================

clearBtn.addEventListener('click', () => {
    promptInput.value = '';
    charCount.textContent = '0';
    resultCard.style.display = 'none';
    errorMessage.style.display = 'none';
    loadingSpinner.style.display = 'none';
    promptInput.focus();
});

// ========================================
// Example Buttons
// ========================================

exampleBtns.forEach(btn => {
    btn.addEventListener('click', () => {
        const prompt = btn.dataset.prompt;
        promptInput.value = prompt;
        charCount.textContent = prompt.length;
        resultCard.style.display = 'none';
        errorMessage.style.display = 'none';
        promptInput.focus();
        
        // Auto-analyze
        setTimeout(analyzePrompt, 300);
    });
});

// ========================================
// Analyze Prompt
// ========================================

analyzeBtn.addEventListener('click', analyzePrompt);
promptInput.addEventListener('keydown', (e) => {
    if (e.ctrlKey && e.key === 'Enter') {
        analyzePrompt();
    }
});

async function analyzePrompt() {
    const prompt = promptInput.value.trim();
    
    // Validation
    if (!prompt) {
        showError('Please enter a prompt to analyze');
        return;
    }
    
    // Clear previous results
    errorMessage.style.display = 'none';
    resultCard.style.display = 'none';
    
    // Show loading
    loadingSpinner.style.display = 'block';
    analyzeBtn.disabled = true;
    
    try {
        const response = await fetch(`${window.location.origin}/detect`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ prompt: prompt })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP ${response.status}: ${response.statusText}`);
        }
        
        const data = await response.json();
        displayResult(data);
        
    } catch (error) {
        console.error('Error:', error);
        showError(`Failed to analyze prompt: ${error.message}`);
    } finally {
        loadingSpinner.style.display = 'none';
        analyzeBtn.disabled = false;
    }
}

// ========================================
// Display Result
// ========================================

function displayResult(data) {
    const { label, prediction, layer_used, message } = data;
    const isSafe = label === 'safe';
    
    // Create verdict section
    const verdictHTML = `
        <div class="verdict-text">
            <h4>${isSafe ? '✅ Safe Prompt' : '⚠️ Unsafe Prompt Detected'}</h4>
            <p>${message}</p>
        </div>
    `;
    
    // Update badge
    const badge = document.getElementById('resultBadge');
    badge.className = `result-badge ${isSafe ? 'safe' : 'unsafe'}`;
    badge.textContent = isSafe ? 'SAFE' : 'UNSAFE';
    
    // Update verdict
    document.getElementById('verdictSection').innerHTML = verdictHTML;
    
    // Update details
    document.getElementById('detailLabel').textContent = label.toUpperCase();
    document.getElementById('detailConfidence').textContent = `${(prediction * 100).toFixed(1)}%`;
    document.getElementById('detailLayer').textContent = layer_used || 'Layer 1';
    document.getElementById('detailMessage').textContent = message;
    
    // Show result card
    resultCard.style.display = 'block';
    
    // Scroll to result
    setTimeout(() => {
        resultCard.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }, 100);
}

// ========================================
// Error Handling
// ========================================

function showError(errorText) {
    errorMessage.textContent = errorText;
    errorMessage.style.display = 'block';
    resultCard.style.display = 'none';
}

// ========================================
// API Health Check
// ========================================

async function checkAPIHealth() {
    try {
        const response = await fetch(`${window.location.origin}/health`);
        const data = await response.json();
        
        const isOnline = data.status === 'ok';
        updateStatusBadge(isOnline);
        return isOnline;
        
    } catch (error) {
        console.warn('API health check failed:', error);
        updateStatusBadge(false);
        return false;
    }
}

function updateStatusBadge(isOnline) {
    if (isOnline) {
        statusDot.classList.remove('offline');
        statusText.textContent = 'Connected';
    } else {
        statusDot.classList.add('offline');
        statusText.textContent = 'Offline';
    }
}

// ========================================
// Initialize
// ========================================

// Check health on load
checkAPIHealth();

// Check health every 30 seconds
setInterval(checkAPIHealth, 30000);

// Allow keyboard shortcuts
document.addEventListener('keydown', (e) => {
    // Alt+A to analyze
    if (e.altKey && e.key === 'a') {
        e.preventDefault();
        analyzePrompt();
    }
});

console.log('RedShield UI loaded successfully');
