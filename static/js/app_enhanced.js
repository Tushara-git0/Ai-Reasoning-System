// Global state
let selectedMode = 'quick';
let voiceAnswerEnabled = true;
let recentQueries = JSON.parse(localStorage.getItem('recentQueries') || '[]');

// Mode selection
function selectMode(mode) {
    selectedMode = mode;
    document.querySelectorAll('.mode-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    document.querySelector(`[data-mode="${mode}"]`).classList.add('active');
}

// Main solve function
async function solveProblem() {
    const problem = document.getElementById('problemInput').value.trim();
    if (!problem) { 
        alert('Please enter a problem'); 
        return; 
    }
    
    document.getElementById('solveBtn').disabled = true;
    document.getElementById('loading').style.display = 'block';
    document.getElementById('resultSection').style.display = 'none';
    document.getElementById('safetyWarning').style.display = 'none';
    
    try {
        const response = await fetch('/api/solve', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ 
                problem: problem,
                mode: selectedMode 
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            displayResult(data);
            saveToLocalStorage(problem);
            speakAnswer(data.reasoning);
            loadHistory();
            loadStats();
        } else {
            alert('Error: ' + data.error);
        }
    } catch (error) {
        alert('Error: ' + error.message);
    } finally {
        document.getElementById('solveBtn').disabled = false;
        document.getElementById('loading').style.display = 'none';
    }
}

// Display result with all enhancements
function displayResult(data) {
    // Show result section
    document.getElementById('resultSection').style.display = 'block';
    
    // Display safety warnings
    if (!data.safety.is_safe && data.safety.warnings.length > 0) {
        const warningDiv = document.getElementById('safetyWarning');
        warningDiv.innerHTML = `
            <strong>⚠️ Safety Warning:</strong><br>
            ${data.safety.warnings.join(', ')}<br>
            <small>This query may contain fictional entities, contradictions, or impossible scenarios.</small>
        `;
        warningDiv.style.display = 'block';
    }
    
    // Display confidence badge
    const confidenceDiv = document.getElementById('confidenceBadge');
    const confidenceClass = `confidence-${data.confidence.level.toLowerCase().replace(' ', '-')}`;
    confidenceDiv.innerHTML = `
        <span class="confidence-badge ${confidenceClass}">
            Confidence: ${Math.round(data.confidence.score * 100)}% (${data.confidence.level})
        </span>
    `;
    
    // Display metadata
    const metadataDiv = document.getElementById('metadata');
    metadataDiv.innerHTML = `
        <strong>Query Type:</strong> ${data.metadata.query_type} | 
        <strong>Complexity:</strong> ${data.metadata.complexity} | 
        <strong>Mode:</strong> ${data.mode} |
        <strong>Built-in Solver:</strong> ${data.metadata.has_builtin_solver ? 'Yes' : 'No'}
    `;
    
    // Display main result
    document.getElementById('result').innerHTML = formatReasoning(data.reasoning);
    
    // Display visualization
    document.getElementById('visualization').textContent = data.visualization || 'No visualization available';
}

// Toggle visualization
function toggleVisualization() {
    const viz = document.getElementById('visualization');
    viz.style.display = viz.style.display === 'none' ? 'block' : 'none';
}

// Format reasoning text
function formatReasoning(text) {
    return text
        .replace(/## (.*)/g, '<h2>$1</h2>')
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        .replace(/\n\n/g, '<br><br>')
        .replace(/Step (\d+):/g, '<strong>Step $1:</strong>')
        .replace(/• /g, '&bull; ');
}

// Voice input
function startVoiceInput() {
    if ('speechSynthesis' in window) {
        speechSynthesis.cancel();
    }
    
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    
    if (!SpeechRecognition) {
        alert('Voice input requires Chrome, Edge, or Safari browser.');
        return;
    }
    
    const recognition = new SpeechRecognition();
    recognition.lang = 'en-US';
    recognition.continuous = false;
    recognition.interimResults = true;
    
    const voiceBtn = document.getElementById('voiceBtn');
    const voiceStatus = document.getElementById('voiceStatus');
    const problemInput = document.getElementById('problemInput');
    
    voiceBtn.style.background = 'linear-gradient(135deg, #f44336 0%, #d32f2f 100%)';
    voiceBtn.innerHTML = '🔴 Listening...';
    voiceBtn.disabled = true;
    voiceStatus.style.display = 'inline';
    voiceStatus.style.color = '#64b5f6';
    voiceStatus.textContent = '🎤 Listening... Speak now';
    problemInput.placeholder = 'Listening...';
    
    let finalTranscript = '';
    
    recognition.onresult = (event) => {
        let interimTranscript = '';
        
        for (let i = event.resultIndex; i < event.results.length; i++) {
            const transcript = event.results[i][0].transcript;
            if (event.results[i].isFinal) {
                finalTranscript += transcript + ' ';
            } else {
                interimTranscript += transcript;
            }
        }
        
        if (interimTranscript) {
            voiceStatus.textContent = '🎤 Hearing: "' + interimTranscript + '"';
        }
        
        if (finalTranscript) {
            problemInput.value = finalTranscript.trim();
            voiceStatus.textContent = '✅ Got it: "' + finalTranscript.trim() + '"';
            voiceStatus.style.color = '#4caf50';
        }
    };
    
    recognition.onerror = (event) => {
        let errorMessage = '';
        if (event.error === 'not-allowed') {
            errorMessage = '❌ Microphone blocked! Allow access in browser settings.';
        } else if (event.error === 'no-speech') {
            errorMessage = '⚠️ No speech detected. Try again.';
        } else if (event.error === 'audio-capture') {
            errorMessage = '❌ No microphone found.';
        } else {
            errorMessage = '⚠️ Try again or type your question.';
        }
        
        voiceStatus.textContent = errorMessage;
        voiceStatus.style.color = '#f44336';
        setTimeout(() => { voiceStatus.style.display = 'none'; }, 5000);
    };
    
    recognition.onend = () => {
        voiceBtn.style.background = 'linear-gradient(135deg, #e91e63 0%, #c2185b 100%)';
        voiceBtn.innerHTML = '🎤 Voice Input';
        voiceBtn.disabled = false;
        problemInput.placeholder = 'Example: If A > B > C > D, who is the second smallest?';
        
        if (finalTranscript) {
            setTimeout(() => { voiceStatus.style.display = 'none'; }, 2000);
        }
    };
    
    recognition.start();
}

// Voice answer
function speakAnswer(reasoning) {
    if (!voiceAnswerEnabled) return;
    
    const lines = reasoning.split('\n');
    let finalAnswer = '';
    let foundFinalAnswer = false;
    
    for (let line of lines) {
        if (line.includes('## Final Answer') || line.includes('## ANSWER')) {
            foundFinalAnswer = true;
            continue;
        }
        if (foundFinalAnswer && line.trim()) {
            finalAnswer += line + ' ';
        }
    }
    
    if (finalAnswer && 'speechSynthesis' in window) {
        const utterance = new SpeechSynthesisUtterance(finalAnswer.substring(0, 200));
        utterance.rate = 1.0;
        utterance.pitch = 1.0;
        utterance.volume = 1.0;
        speechSynthesis.speak(utterance);
    }
}

function toggleVoiceAnswer() {
    voiceAnswerEnabled = !voiceAnswerEnabled;
    const btn = document.getElementById('voiceAnswerBtn');
    
    if (voiceAnswerEnabled) {
        btn.innerHTML = '🔊 Voice Answer: ON';
        btn.style.background = 'linear-gradient(135deg, #4caf50 0%, #388e3c 100%)';
    } else {
        btn.innerHTML = '🔇 Voice Answer: OFF';
        btn.style.background = 'linear-gradient(135deg, #757575 0%, #616161 100%)';
        if ('speechSynthesis' in window) {
            speechSynthesis.cancel();
        }
    }
}

// LocalStorage management
function saveToLocalStorage(query) {
    recentQueries.unshift({
        query: query,
        timestamp: new Date().toISOString()
    });
    
    // Keep only last 10
    recentQueries = recentQueries.slice(0, 10);
    localStorage.setItem('recentQueries', JSON.stringify(recentQueries));
}

// History management
function toggleHistory() {
    const history = document.getElementById('history');
    const toggle = document.getElementById('historyToggle');
    
    if (history.style.display === 'none') {
        history.style.display = 'block';
        toggle.textContent = '(Click to collapse)';
        loadHistory();
    } else {
        history.style.display = 'none';
        toggle.textContent = '(Click to expand)';
    }
}

async function loadHistory() {
    const response = await fetch('/api/history');
    const data = await response.json();
    const html = data.map(item => `
        <div class="history-item" style="display: flex; justify-content: space-between; align-items: center;">
            <div onclick="showItem(${item.id})" style="flex: 1; cursor: pointer;">
                <div>${item.problem.substring(0, 100)}...</div>
                <div style="font-size:12px;color:#90caf9">
                    ${new Date(item.timestamp).toLocaleString()} | 
                    Type: ${item.query_type || 'N/A'} | 
                    Confidence: ${item.confidence ? Math.round(item.confidence * 100) + '%' : 'N/A'}
                </div>
            </div>
            <button onclick="deleteHistoryItem(${item.id})" class="action-btn" style="background: linear-gradient(135deg, #d32f2f 0%, #b71c1c 100%); padding: 5px 12px; font-size: 14px; margin-left: 10px;">
                🗑️ Delete
            </button>
        </div>
    `).join('');
    document.getElementById('history').innerHTML = html || '<p style="color: #64b5f6;">No history yet</p>';
}

async function deleteHistoryItem(id) {
    if (!confirm('Delete this query?')) return;
    const response = await fetch(`/api/history/delete/${id}`, { method: 'DELETE' });
    if (response.ok) {
        loadHistory();
        loadStats();
    }
}

async function clearAllHistory() {
    if (!confirm('Delete all queries? This cannot be undone!')) return;
    const response = await fetch('/api/history/clear', { method: 'DELETE' });
    if (response.ok) {
        loadHistory();
        loadStats();
    }
}

async function loadStats() {
    const response = await fetch('/api/stats');
    const data = await response.json();
    document.getElementById('stats').textContent = data.total_queries;
}

async function loadAgents() {
    try {
        const response = await fetch('/api/agents');
        const data = await response.json();
        document.getElementById('agents').textContent = data.count;
    } catch {
        document.getElementById('agents').textContent = '0';
    }
}

function showItem(id) {
    fetch('/api/history').then(r => r.json()).then(data => {
        const item = data.find(i => i.id === id);
        if (item) {
            document.getElementById('problemInput').value = item.problem;
            document.getElementById('result').innerHTML = formatReasoning(item.reasoning);
            document.getElementById('resultSection').style.display = 'block';
            
            // Show confidence if available
            if (item.confidence) {
                const confidenceDiv = document.getElementById('confidenceBadge');
                const score = Math.round(item.confidence * 100);
                let level = 'Medium';
                if (score >= 90) level = 'Very High';
                else if (score >= 75) level = 'High';
                else if (score >= 60) level = 'Medium';
                else if (score >= 40) level = 'Low';
                else level = 'Very Low';
                
                const confidenceClass = `confidence-${level.toLowerCase().replace(' ', '-')}`;
                confidenceDiv.innerHTML = `
                    <span class="confidence-badge ${confidenceClass}">
                        Confidence: ${score}% (${level})
                    </span>
                `;
            }
        }
    });
}

// Initialize on load
window.onload = () => { 
    loadHistory(); 
    loadStats(); 
    loadAgents();
};
