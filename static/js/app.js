async function solveProblem() {
    const problem = document.getElementById('problemInput').value.trim();
    if (!problem) { alert('Please enter a problem'); return; }
    document.getElementById('solveBtn').disabled = true;
    document.getElementById('loading').style.display = 'block';
    document.getElementById('resultSection').style.display = 'none';
    try {
        const response = await fetch('/api/solve', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ problem })
        });
        const data = await response.json();
        if (response.ok) {
            // Format main reasoning
            let resultHTML = formatReasoning(data.reasoning);
            
            // Add logical analysis if present
            if (data.logical_structure || data.validity || data.reasoning_type) {
                resultHTML += formatLogicalAnalysis(data);
            }
            
            // COGNITIVE FRAMEWORK FEATURES - Always display
            if (data.transparency) {
                resultHTML += formatTransparency(data.transparency);
            }
            if (data.bias) {
                resultHTML += formatBiasCheck(data.bias);
            }
            if (data.self_check) {
                resultHTML += formatSelfValidation(data.self_check);
            }
            if (data.confidence) {
                resultHTML += formatConfidence(data.confidence);
            }
            
            document.getElementById('result').innerHTML = resultHTML;
            document.getElementById('resultSection').style.display = 'block';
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

function speakAnswer(reasoning) {
    // Check if voice answer is enabled
    if (!voiceAnswerEnabled) {
        return; // Voice answer disabled
    }
    
    const lines = reasoning.split('\n');
    let finalAnswer = '';
    let foundAnswer = false;
    
    for (let line of lines) {
        if (line.includes('## ANSWER') || line.includes('## Final Answer')) {
            foundAnswer = true;
            continue;
        }
        if (foundAnswer && line.trim() && !line.includes('##')) {
            finalAnswer += line.trim() + ' ';
            if (finalAnswer.length > 150) break; // Limit length
        }
    }
    
    if (finalAnswer && 'speechSynthesis' in window) {
        const utterance = new SpeechSynthesisUtterance(finalAnswer.substring(0, 200));
        utterance.rate = 0.9;
        utterance.pitch = 1.0;
        utterance.volume = 1.0;
        speechSynthesis.speak(utterance);
    }
}

function startVoiceInput() {
    // Stop any ongoing speech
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
        problemInput.placeholder = 'Example: A train travels 120 km per hour, how much time to go from Bapatla to Hyderabad?';
        
        if (finalTranscript) {
            setTimeout(() => { voiceStatus.style.display = 'none'; }, 2000);
        }
    };
    
    recognition.start();
}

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

function formatReasoning(text) {
    return text.replace(/## (.*)/g, '<h2>$1</h2>').replace(/\n\n/g, '<br><br>').replace(/Step (\d+):/g, '<strong>Step $1:</strong>');
}

function formatLogicalAnalysis(data) {
    let html = '<div style="margin-top: 30px; padding: 20px; background: rgba(100, 181, 246, 0.1); border-left: 4px solid #64b5f6; border-radius: 8px;">';
    
    // Logical Structure
    if (data.logical_structure) {
        html += '<h2 style="color: #64b5f6; margin-top: 0;">LOGICAL STRUCTURE</h2>';
        
        // Premises
        if (data.logical_structure.premise_symbols) {
            data.logical_structure.premise_symbols.forEach(p => {
                html += `<div style="margin: 10px 0;"><strong>Premise ${p.premise_number}:</strong> ${p.symbol}</div>`;
            });
        }
        
        // Conclusion
        if (data.logical_structure.conclusion_symbol) {
            html += `<div style="margin: 10px 0;"><strong>Conclusion:</strong> ${data.logical_structure.conclusion_symbol}</div>`;
        }
        
        // Logic Type
        if (data.logical_structure.logic_type) {
            html += `<div style="margin: 15px 0; padding: 10px; background: rgba(255,255,255,0.1); border-radius: 5px;"><strong>Logic Type:</strong> ${data.logical_structure.logic_type}</div>`;
        }
    }
    
    // Reasoning Type
    if (data.reasoning_type) {
        html += `<h2 style="color: #64b5f6; margin-top: 20px;">REASONING TYPE</h2>`;
        html += `<div style="font-size: 16px;">${data.reasoning_type}</div>`;
    }
    
    // Validity
    if (data.validity) {
        html += `<h2 style="color: #64b5f6; margin-top: 20px;">VALIDITY</h2>`;
        const validityColor = data.validity === 'Valid' ? '#4caf50' : data.validity === 'Contradictory' ? '#f44336' : '#ff9800';
        html += `<div style="font-size: 18px; font-weight: bold; color: ${validityColor};">${data.validity}</div>`;
    }
    
    // Confidence
    if (data.confidence) {
        html += `<h2 style="color: #64b5f6; margin-top: 20px;">CONFIDENCE</h2>`;
        html += `<div style="font-size: 24px; font-weight: bold; color: #4caf50;">${data.confidence.confidence_score}%</div>`;
        if (data.confidence.confidence_reason) {
            html += `<div style="margin-top: 10px; font-style: italic;">${data.confidence.confidence_reason}</div>`;
        }
    }
    
    html += '</div>';
    return html;
}

async function loadHistory() {
    const response = await fetch('/api/history');
    const data = await response.json();
    const html = data.map(item => `
        <div class="history-item" style="display: flex; justify-content: space-between; align-items: center;">
            <div onclick="showItem(${item.id})" style="flex: 1; cursor: pointer;">
                <div>${item.problem.substring(0, 100)}...</div>
                <div style="font-size:12px;color:#90caf9">${new Date(item.timestamp).toLocaleString()}</div>
            </div>
            <button onclick="deleteHistoryItem(${item.id})" class="action-btn" style="background: linear-gradient(135deg, #d32f2f 0%, #b71c1c 100%); padding: 5px 12px; font-size: 14px; margin-left: 10px;">🗑️ Delete</button>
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

function showItem(id) {
    fetch('/api/history').then(r => r.json()).then(data => {
        const item = data.find(i => i.id === id);
        if (item) {
            document.getElementById('problemInput').value = item.problem;
            document.getElementById('result').innerHTML = formatReasoning(item.reasoning);
            document.getElementById('resultSection').style.display = 'block';
        }
    });
}

window.onload = () => { loadHistory(); loadStats(); };

let voiceAnswerEnabled = true;

function toggleVoiceAnswer() {
    voiceAnswerEnabled = !voiceAnswerEnabled;
    const btn = document.getElementById('voiceAnswerBtn');
    
    if (voiceAnswerEnabled) {
        btn.innerHTML = '🔊 Voice Answer: ON';
        btn.style.background = 'linear-gradient(135deg, #4caf50 0%, #388e3c 100%)';
    } else {
        btn.innerHTML = '🔇 Voice Answer: OFF';
        btn.style.background = 'linear-gradient(135deg, #757575 0%, #616161 100%)';
        // Stop any ongoing speech
        if ('speechSynthesis' in window) {
            speechSynthesis.cancel();
        }
    }
}

function formatTransparency(transparency) {
    const scoreColor = transparency.transparency_score >= 80 ? '#4caf50' : transparency.transparency_score >= 60 ? '#ff9800' : '#f44336';
    let html = `<div style="margin-top: 25px; padding: 20px; background: rgba(33, 150, 243, 0.08); border-left: 4px solid #2196f3; border-radius: 8px;">
        <h2 style="color: #2196f3; margin-top: 0; font-size: 20px;">🔍 TRANSPARENCY SCORE</h2>
        <div style="font-size: 32px; font-weight: bold; color: ${scoreColor}; margin: 15px 0;">${transparency.transparency_score}%</div>
        <div style="margin: 10px 0;"><strong>Ambiguity Level:</strong> <span style="color: ${transparency.ambiguity_level === 'Low' ? '#4caf50' : transparency.ambiguity_level === 'Medium' ? '#ff9800' : '#f44336'};">${transparency.ambiguity_level}</span></div>
        <div style="margin: 10px 0;"><strong>Assumptions Detected:</strong> ${transparency.assumptions_detected}</div>`;
    
    if (transparency.clarity_factors && transparency.clarity_factors.length > 0) {
        html += '<div style="margin-top: 15px;"><strong>Clarity Factors:</strong><ul style="margin: 5px 0;">';
        transparency.clarity_factors.forEach(factor => {
            html += `<li>${factor}</li>`;
        });
        html += '</ul></div>';
    }
    
    html += '</div>';
    return html;
}

function formatBiasCheck(bias) {
    const statusColor = bias.bias_free ? '#4caf50' : '#ff9800';
    const statusText = bias.bias_free ? '✅ No Biases Detected' : `⚠️ ${bias.biases_detected} Bias(es) Detected`;
    
    let html = `<div style="margin-top: 25px; padding: 20px; background: rgba(255, 152, 0, 0.08); border-left: 4px solid #ff9800; border-radius: 8px;">
        <h2 style="color: #ff9800; margin-top: 0; font-size: 20px;">🧠 COGNITIVE BIAS CHECK</h2>
        <div style="font-size: 20px; font-weight: bold; color: ${statusColor}; margin: 15px 0;">${statusText}</div>`;
    
    if (bias.bias_list && bias.bias_list.length > 0) {
        html += '<div style="margin-top: 15px;">';
        bias.bias_list.forEach(b => {
            html += `<div style="margin: 12px 0; padding: 12px; background: rgba(255,255,255,0.1); border-radius: 5px; border-left: 3px solid #ff9800;">
                <strong style="color: #ff9800;">${b.type}:</strong><br>
                <span style="margin-top: 5px; display: block;">${b.explanation}</span>
            </div>`;
        });
        html += '</div>';
    }
    
    html += '</div>';
    return html;
}

function formatSelfValidation(selfCheck) {
    const statusColor = selfCheck.validation_passed ? '#4caf50' : '#f44336';
    const statusText = selfCheck.validation_passed ? '✅ VALIDATION PASSED' : '❌ ISSUES DETECTED';
    const scoreColor = selfCheck.integrity_score >= 80 ? '#4caf50' : selfCheck.integrity_score >= 60 ? '#ff9800' : '#f44336';
    
    let html = `<div style="margin-top: 25px; padding: 20px; background: rgba(76, 175, 80, 0.08); border-left: 4px solid #4caf50; border-radius: 8px;">
        <h2 style="color: #4caf50; margin-top: 0; font-size: 20px;">🛡️ SELF-VALIDATION</h2>
        <div style="font-size: 20px; font-weight: bold; color: ${statusColor}; margin: 15px 0;">${statusText}</div>
        <div style="margin: 10px 0;"><strong>Integrity Score:</strong> <span style="font-size: 24px; font-weight: bold; color: ${scoreColor};">${selfCheck.integrity_score}%</span></div>`;
    
    if (selfCheck.issues_found && selfCheck.issues_found.length > 0) {
        html += '<div style="margin-top: 15px;"><strong style="color: #f44336;">Issues Found:</strong><ul style="margin: 5px 0;">';
        selfCheck.issues_found.forEach(issue => {
            html += `<li><strong>${issue.type}</strong> (${issue.severity}): ${issue.description}</li>`;
        });
        html += '</ul></div>';
    }
    
    if (selfCheck.warnings && selfCheck.warnings.length > 0) {
        html += '<div style="margin-top: 15px;"><strong style="color: #ff9800;">Warnings:</strong><ul style="margin: 5px 0;">';
        selfCheck.warnings.forEach(warning => {
            html += `<li><strong>${warning.type}</strong> (${warning.severity}): ${warning.description}</li>`;
        });
        html += '</ul></div>';
    }
    
    html += '</div>';
    return html;
}

function formatConfidence(confidence) {
    const scoreColor = confidence.confidence_score >= 90 ? '#4caf50' : confidence.confidence_score >= 70 ? '#64b5f6' : confidence.confidence_score >= 50 ? '#ff9800' : '#f44336';
    const level = confidence.confidence_level || 'Medium';
    
    let html = `<div style="margin-top: 25px; padding: 20px; background: rgba(156, 39, 176, 0.08); border-left: 4px solid #9c27b0; border-radius: 8px;">
        <h2 style="color: #9c27b0; margin-top: 0; font-size: 20px;">📊 CONFIDENCE SCORE</h2>
        <div style="font-size: 36px; font-weight: bold; color: ${scoreColor}; margin: 15px 0;">${confidence.confidence_score}%</div>
        <div style="margin: 10px 0; font-size: 16px;"><strong>Level:</strong> <span style="color: ${scoreColor};">${level}</span></div>
        <div style="margin: 15px 0; padding: 12px; background: rgba(255,255,255,0.05); border-radius: 5px; font-style: italic;">
            ${confidence.confidence_reason}
        </div>
    </div>`;
    
    return html;
}
