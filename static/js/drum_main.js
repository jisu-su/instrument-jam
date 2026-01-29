const drumPads = document.querySelectorAll('.drum-pad');
const sounds = {};

// Preload sounds
drumPads.forEach(pad => {
    const soundName = pad.getAttribute('data-sound');
    const audio = new Audio(`static/audio/${soundName}`);
    sounds[soundName] = audio;
});

function playSoundAndAnimate(soundName) {
    const audio = sounds[soundName];
    if (audio) {
        audio.currentTime = 0; // Rewind to the start
        audio.play();

        const pad = document.querySelector(`.drum-pad[data-sound="${soundName}"]`);
        if (pad) {
            pad.classList.add('playing');
        }
    }
}

// Mouse click event listeners
drumPads.forEach(pad => {
    pad.addEventListener('click', () => {
        const soundName = pad.getAttribute('data-sound');
        playSoundAndAnimate(soundName);
    });

    pad.addEventListener('transitionend', () => {
        pad.classList.remove('playing');
    });
});

// Keyboard event listeners
window.addEventListener('keydown', (e) => {
    let soundName;

    switch (e.key.toUpperCase()) {
        case 'D': // Hi-Hat
            soundName = 'hihat.wav';
            break;
        case 'F': // Snare
            soundName = 'snare.wav';
            break;
        case 'J': // Kick
            soundName = 'kick.wav';
            break;
        case 'K': // Cymbal
            soundName = 'cymbal.wav';
            break;
        default:
            return; // Exit if it's not a drum key
    }

    // Prevent repeated sounds if key is held down
    if (e.repeat) {
        return;
    }

    playSoundAndAnimate(soundName);
});
