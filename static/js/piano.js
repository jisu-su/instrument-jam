document.addEventListener('DOMContentLoaded', () => {
    const pianoContainer = document.querySelector('.piano');
    const transposeLevelEl = document.getElementById('transpose-level');
    const transposeDownBtn = document.getElementById('transpose-down');
    const transposeUpBtn = document.getElementById('transpose-up');
    const octaveLevelEl = document.getElementById('octave-level');
    const octaveDownBtn = document.getElementById('octave-down');
    const octaveUpBtn = document.getElementById('octave-up');

    let transposeOffset = 0; // in semitones
    let octaveOffset = 0; // in octaves
    let audioContext;

    // --- Sound Engine ---
    function getAudioContext() {
        if (!audioContext) {
            audioContext = new (window.AudioContext || window.webkitAudioContext)();
        }
        return audioContext;
    }

    function playNote(frequency, duration = 300) {
        const context = getAudioContext();
        if (!context) return;

        const oscillator = context.createOscillator();
        const gainNode = context.createGain();

        oscillator.type = 'sine'; // 'sine', 'square', 'sawtooth', 'triangle'
        oscillator.frequency.setValueAtTime(frequency, context.currentTime);

        gainNode.gain.setValueAtTime(0.5, context.currentTime);
        gainNode.gain.exponentialRampToValueAtTime(0.001, context.currentTime + duration / 1000);

        oscillator.connect(gainNode);
        gainNode.connect(context.destination);

        oscillator.start(context.currentTime);
        oscillator.stop(context.currentTime + duration / 1000);
    }
    
    // --- Piano & Key Definitions ---
    const keys = [
        // White keys
        { note: 'C4', freq: 261.63, key: 'a', type: 'white' },
        { note: 'D4', freq: 293.66, key: 's', type: 'white' },
        { note: 'E4', freq: 329.63, key: 'd', type: 'white' },
        { note: 'F4', freq: 349.23, key: 'f', type: 'white' },
        { note: 'G4', freq: 392.00, key: 'g', type: 'white' },
        { note: 'A4', freq: 440.00, key: 'h', type: 'white' },
        { note: 'B4', freq: 493.88, key: 'j', type: 'white' },
        { note: 'C5', freq: 523.25, key: 'k', type: 'white' },
        { note: 'D5', freq: 587.33, key: 'l', type: 'white' },
        { note: 'E5', freq: 659.25, key: ';', type: 'white' },
        // Black keys
        { note: 'C#4', freq: 277.18, key: 'w', type: 'black', position: 0 },
        { note: 'D#4', freq: 311.13, key: 'e', type: 'black', position: 1 },
        { note: 'F#4', freq: 369.99, key: 't', type: 'black', position: 3 },
        { note: 'G#4', freq: 415.30, key: 'y', type: 'black', position: 4 },
        { note: 'A#4', freq: 466.16, key: 'u', type: 'black', position: 5 },
        { note: 'C#5', freq: 554.37, key: 'o', type: 'black', position: 7 },
        { note: 'D#5', freq: 622.25, key: 'p', type: 'black', position: 8 },
    ];

    const keyMap = {}; // For quick lookup by keyboard key

    // --- Create UI & Event Listeners ---
    let whiteKeyIndex = 0;
    keys.forEach(keyInfo => {
        const keyElement = document.createElement('div');
        keyElement.classList.add('key', `${keyInfo.type}-key`);
        keyElement.dataset.note = keyInfo.note;

        if (keyInfo.type === 'white') {
            keyElement.style.left = `${whiteKeyIndex * 60}px`;
            whiteKeyIndex++;
        } else {
            // Position black keys relative to the preceding white key
            keyElement.style.left = `${(keyInfo.position * 60) + 40}px`;
        }

        pianoContainer.appendChild(keyElement);
        keyInfo.element = keyElement;
        keyMap[keyInfo.key] = keyInfo;

        // Mouse interaction
        keyElement.addEventListener('mousedown', () => handleKeyPress(keyInfo));
    });

    // --- Core Interaction Logic ---
    function handleKeyPress(keyInfo) {
        if (!keyInfo) return;

        // Play sound
        const totalOffset = transposeOffset + (octaveOffset * 12);
        const transposedFreq = keyInfo.freq * Math.pow(2, totalOffset / 12);
        playNote(transposedFreq);

        // Visual feedback
        const keyElement = keyInfo.element;
        keyElement.classList.add('pressed');
        setTimeout(() => keyElement.classList.remove('pressed'), 200);
    }
    
    // Keyboard interaction
    document.addEventListener('keydown', (e) => {
        // Prevent sound repeating when holding a key
        if (e.repeat) return;
        
        // On first press, ensure AudioContext is created by user gesture
        getAudioContext(); 
        
        const key = e.key.toLowerCase();
        
        if (keyMap[key]) {
            handleKeyPress(keyMap[key]);
        } else if (key === 'z') {
            transpose(-1);
        } else if (key === 'x') {
            transpose(1);
        } else if (key === ',') {
            shiftOctave(-1);
        } else if (key === '.') {
            shiftOctave(1);
        }
    });

    // --- Control Logic ---
    function transpose(semitones) {
        transposeOffset += semitones;
        updateTransposeDisplay();
    }

    function updateTransposeDisplay() {
        transposeLevelEl.textContent = `Transpose: ${transposeOffset}`;
    }

    function shiftOctave(octaves) {
        octaveOffset += octaves;
        updateOctaveDisplay();
    }

    function updateOctaveDisplay() {
        octaveLevelEl.textContent = `Octave: ${octaveOffset}`;
    }



    transposeDownBtn.addEventListener('click', () => transpose(-1));
    transposeUpBtn.addEventListener('click', () => transpose(1));
    octaveDownBtn.addEventListener('click', () => shiftOctave(-1));
    octaveUpBtn.addEventListener('click', () => shiftOctave(1));

    console.log("Piano ready. Mapped keys: A,S,D,F,G,H,J,K,L,; and W,E,T,Y,U,O,P. Transpose with Z,X. Shift octave with , and .");
});
