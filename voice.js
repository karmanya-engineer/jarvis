// Add to voise.js
const voiceVolume = document.getElementById('voiceVolume');
const volumeValue = document.getElementById('volumeValue');

// Add to event listeners
voiceVolume.addEventListener('input', function() {
    volumeValue.textContent = `${this.value}%`;
    saveVoicePreferences();
});

// Update applyVoiceProfile function
function applyVoiceProfile(profile) {
    const profiles = {
        'default': { speed: 1.0, pitch: 0, volume: 100 },
        'warm': { speed: 1.1, pitch: -2, volume: 90 },
        'professional': { speed: 0.95, pitch: 1, volume: 100 }
    };
    
    const settings = profiles[profile] || profiles['default'];
    voiceSpeedCustom.value = settings.speed;
    speedValue.textContent = `${settings.speed}x`;
    voicePitch.value = settings.pitch;
    voiceVolume.value = settings.volume;
    volumeValue.textContent = `${settings.volume}%`;
    updatePitchDisplay(settings.pitch);
}

// Update save/load functions to include volume