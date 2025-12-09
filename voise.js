// Voice profile management
const voiceProfile = document.getElementById('voiceProfile');
const customVoiceSettings = document.getElementById('customVoiceSettings');
const voiceSpeedCustom = document.getElementById('voiceSpeedCustom');
const speedValue = document.getElementById('speedValue');
const voicePitch = document.getElementById('voicePitch');
const pitchValue = document.getElementById('pitchValue');

voiceProfile.addEventListener('change', function() {
    if (this.value === 'custom') {
        customVoiceSettings.classList.remove('hidden');
    } else {
        customVoiceSettings.classList.add('hidden');
        applyVoiceProfile(this.value);
    }
    saveVoicePreferences();
});

voiceSpeedCustom.addEventListener('input', function() {
    speedValue.textContent = `${this.value}x`;
    saveVoicePreferences();
});

voicePitch.addEventListener('input', function() {
    const pitch = parseInt(this.value);
    pitchValue.textContent = 
        pitch === 0 ? 'Normal' : 
        pitch > 0 ? `Higher (${pitch})` : `Lower (${Math.abs(pitch)})`;
    saveVoicePreferences();
});

function applyVoiceProfile(profile) {
    const profiles = {
        'default': { speed: 1.0, pitch: 0 },
        'warm': { speed: 1.1, pitch: -2 },
        'professional': { speed: 0.95, pitch: 1 }
    };
    
    const settings = profiles[profile] || profiles['default'];
    voiceSpeedCustom.value = settings.speed;
    speedValue.textContent = `${settings.speed}x`;
    voicePitch.value = settings.pitch;
    updatePitchDisplay(settings.pitch);
}

function updatePitchDisplay(pitch) {
    pitchValue.textContent = 
        pitch === 0 ? 'Normal' : 
        pitch > 0 ? `Higher (${pitch})` : `Lower (${Math.abs(pitch)})`;
}

function saveVoicePreferences() {
    const voiceSettings = {
        profile: voiceProfile.value,
        speed: parseFloat(voiceSpeedCustom.value),
        pitch: parseInt(voicePitch.value)
    };
    localStorage.setItem('voiceSettings', JSON.stringify(voiceSettings));
}

function loadVoicePreferences() {
    const savedSettings = localStorage.getItem('voiceSettings');
    if (savedSettings) {
        const settings = JSON.parse(savedSettings);
        voiceProfile.value = settings.profile;
        if (settings.profile === 'custom') {
            customVoiceSettings.classList.remove('hidden');
        }
        voiceSpeedCustom.value = settings.speed;
        speedValue.textContent = `${settings.speed}x`;
        voicePitch.value = settings.pitch;
        updatePitchDisplay(settings.pitch);
    }
}

// Enhanced features
document.getElementById('readAloudBtn').addEventListener('click', function() {
    if (conversationHistory.length > 0) {
        const lastMessage = conversationHistory[conversationHistory.length - 1];
        if (lastMessage.sender === 'ai') {
            speak(lastMessage.message);
        }
    }
});

document.getElementById('summarizeBtn').addEventListener('click', function() {
    if (conversationHistory.length > 3) {
        showTypingIndicator();
        updateStatus('Summarizing...', 'thinking');
        
        // In a real app, this would call your backend
        setTimeout(() => {
            const summary = generateConversationSummary();
            addMessageToConversation('ai', `Here's a summary of our conversation:\n\n${summary}`);
            hideTypingIndicator();
            updateStatus('Ready', 'ready');
        }, 1500);
    }
});

document.getElementById('translateBtn').addEventListener('click', function() {
    // Translation functionality would be implemented here
    alert('Translation feature will be implemented in the next version');
});

function generateConversationSummary() {
    // This is a mock implementation - in a real app, you'd use an AI summarizer
    const userMessages = conversationHistory
        .filter(msg => msg.sender === 'user')
        .map(msg => msg.message);
    
    const topics = userMessages.join(', ').match(/\b(\w{4,})\b/g) || [];
    const wordCount = {};
    
    topics.forEach(word => {
        word = word.toLowerCase();// Add these to voise.js
document.getElementById('previewVoice').addEventListener('click', function() {
    const previewText = "Hello! This is a preview of your current voice settings.";
    const profile = voiceProfile.value;
    let settings;
    
    if (profile === 'custom') {
        settings = {
            speed: parseFloat(voiceSpeedCustom.value),
            pitch: parseInt(voicePitch.value),
            volume: parseInt(voiceVolume.value)
        };
    } else {
        settings = getProfileSettings(profile);
    }
    
    // Visual feedback
    this.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Playing...';
    
    // Call your speech synthesis function
    speak(previewText, settings).then(() => {
        this.innerHTML = '<i class="fas fa-play"></i> Preview';
    });
});

// New function to get profile settings
function getProfileSettings(profile) {
    const profiles = {
        'default': { speed: 1.0, pitch: 0, volume: 100 },
        'warm': { speed: 1.1, pitch: -2, volume: 90 },
        'professional': { speed: 0.95, pitch: 1, volume: 100 }
    };
    return profiles[profile] || profiles['default'];
}

// Update save/load functions to include volume
function saveVoicePreferences() {
    const voiceSettings = {
        profile: voiceProfile.value,
        speed: parseFloat(voiceSpeedCustom.value),
        pitch: parseInt(voicePitch.value),
        volume: parseInt(voiceVolume.value)
    };
    localStorage.setItem('voiceSettings', JSON.stringify(voiceSettings));
}

function loadVoicePreferences() {
    const savedSettings = localStorage.getItem('voiceSettings');
    if (savedSettings) {
        const settings = JSON.parse(savedSettings);
        voiceProfile.value = settings.profile;
        voiceSpeedCustom.value = settings.speed;
        voicePitch.value = settings.pitch;
        voiceVolume.value = settings.volume || 100; // Default to 100 if not set
        
        speedValue.textContent = `${settings.speed}x`;
        pitchValue.textContent = settings.pitch === 0 ? 'Normal' : 
                               settings.pitch > 0 ? `Higher (${settings.pitch})` : 
                               `Lower (${Math.abs(settings.pitch)})`;
        volumeValue.textContent = `${settings.volume || 100}%`;
        
        if (settings.profile === 'custom') {
            customVoiceSettings.classList.remove('hidden');
        }
    }
}

// Add new preset saving functionality
document.getElementById('savePresetBtn').addEventListener('click', function() {
    const presetName = prompt("Enter a name for this voice preset:");
    if (presetName) {
        const presets = JSON.parse(localStorage.getItem('voicePresets') || {});
        presets[presetName] = {
            speed: parseFloat(voiceSpeedCustom.value),
            pitch: parseInt(voicePitch.value),
            volume: parseInt(voiceVolume.value)
        };
        localStorage.setItem('voicePresets', JSON.stringify(presets));
        alert(`Preset "${presetName}" saved successfully!`);
    }
});
        wordCount[word] = (wordCount[word] || 0) + 1;
    });
    
    const topTopics = Object.entries(wordCount)
        .sort((a, b) => b[1] - a[1])
        .slice(0, 3)
        .map(([word]) => word);
    
    return `We discussed: ${topTopics.join(', ')}. You asked about ${userMessages.length} topics.`;
}

// Initialize voice preferences
loadVoicePreferences();