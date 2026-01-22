const { ipcRenderer } = require('electron');

// UI Elements
const selectSourceBtn = document.getElementById('selectSourceBtn');
const startBtn = document.getElementById('startBtn');
const stopBtn = document.getElementById('stopBtn');
const preview = document.getElementById('preview');
const sourceNameEl = document.getElementById('sourceName');
const sourcePreview = document.getElementById('sourcePreview');
const systemAudioCheck = document.getElementById('systemAudioCheck');
const micAudioCheck = document.getElementById('micAudioCheck');
const recordingStatus = document.getElementById('recordingStatus');
const timerEl = document.getElementById('timer');
const statusMessage = document.getElementById('statusMessage');
const sourceModal = document.getElementById('sourceModal');
const sourceList = document.getElementById('sourceList');
const cancelSourceBtn = document.getElementById('cancelSourceBtn');

// Recording state
let mediaRecorder;
let recordedChunks = [];
let selectedSource = null;
let recordingStream = null;
let timerInterval = null;
let recordingStartTime = 0;

// Event listeners
selectSourceBtn.addEventListener('click', selectSource);
startBtn.addEventListener('click', startRecording);
stopBtn.addEventListener('click', stopRecording);
cancelSourceBtn.addEventListener('click', () => {
  sourceModal.classList.add('hidden');
});

async function selectSource() {
  try {
    const sources = await ipcRenderer.invoke('get-sources');

    sourceList.innerHTML = '';

    sources.forEach(source => {
      const sourceItem = document.createElement('div');
      sourceItem.classList.add('source-item');
      sourceItem.innerHTML = `
        <img src="${source.thumbnail.toDataURL()}" alt="${source.name}">
        <span>${source.name}</span>
      `;

      sourceItem.addEventListener('click', () => {
        selectedSource = source;
        sourceNameEl.textContent = source.name;
        sourcePreview.classList.remove('hidden');
        startBtn.disabled = false;
        sourceModal.classList.add('hidden');
        showStatus('Source selected successfully!', 'success');
      });

      sourceList.appendChild(sourceItem);
    });

    sourceModal.classList.remove('hidden');
  } catch (error) {
    showStatus('Error getting sources: ' + error.message, 'error');
    console.error(error);
  }
}

async function startRecording() {
  try {
    recordedChunks = [];

    // Get screen stream with audio
    const constraints = {
      audio: false,
      video: {
        mandatory: {
          chromeMediaSource: 'desktop',
          chromeMediaSourceId: selectedSource.id
        }
      }
    };

    // Capture screen
    const screenStream = await navigator.mediaDevices.getUserMedia(constraints);

    // Get audio streams
    let audioTracks = [];

    // System audio - we need to capture it by requesting the screen with audio
    if (systemAudioCheck.checked) {
      try {
        // Request screen capture with system audio
        const audioConstraints = {
          audio: {
            mandatory: {
              chromeMediaSource: 'desktop',
              chromeMediaSourceId: selectedSource.id
            }
          },
          video: {
            mandatory: {
              chromeMediaSource: 'desktop',
              chromeMediaSourceId: selectedSource.id
            }
          }
        };

        const streamWithAudio = await navigator.mediaDevices.getUserMedia(audioConstraints);
        const audioTracksFromScreen = streamWithAudio.getAudioTracks();

        if (audioTracksFromScreen.length > 0) {
          audioTracks.push(...audioTracksFromScreen);
        }

        // Stop the video track from this stream since we already have it
        streamWithAudio.getVideoTracks().forEach(track => track.stop());
      } catch (err) {
        console.warn('Could not capture system audio:', err);
        showStatus('Note: System audio capture may not be available. Recording video only.', 'error');
      }
    }

    // Microphone audio
    if (micAudioCheck.checked) {
      try {
        const micStream = await navigator.mediaDevices.getUserMedia({ audio: true, video: false });
        audioTracks.push(...micStream.getAudioTracks());
      } catch (err) {
        console.warn('Could not access microphone:', err);
        showStatus('Note: Microphone access denied.', 'error');
      }
    }

    // Combine video and audio tracks
    const tracks = [...screenStream.getVideoTracks(), ...audioTracks];
    recordingStream = new MediaStream(tracks);

    // Show preview
    preview.srcObject = recordingStream;
    preview.play();

    // Create MediaRecorder
    const options = { mimeType: 'video/webm; codecs=vp9' };
    mediaRecorder = new MediaRecorder(recordingStream, options);

    mediaRecorder.ondataavailable = (event) => {
      if (event.data.size > 0) {
        recordedChunks.push(event.data);
      }
    };

    mediaRecorder.onstop = async () => {
      const blob = new Blob(recordedChunks, { type: 'video/webm' });
      const buffer = Buffer.from(await blob.arrayBuffer());

      // Stop all tracks
      recordingStream.getTracks().forEach(track => track.stop());

      // Save the video
      const result = await ipcRenderer.invoke('save-video', buffer);

      if (result.success) {
        showStatus(`Recording saved to: ${result.path}`, 'success');
      } else {
        showStatus('Recording cancelled', 'error');
      }

      // Clear preview
      preview.srcObject = null;
    };

    // Start recording
    mediaRecorder.start();

    // Update UI
    startBtn.disabled = true;
    stopBtn.disabled = false;
    selectSourceBtn.disabled = true;
    recordingStatus.classList.remove('hidden');

    // Start timer
    recordingStartTime = Date.now();
    updateTimer();
    timerInterval = setInterval(updateTimer, 1000);

    showStatus('Recording started!', 'success');
  } catch (error) {
    showStatus('Error starting recording: ' + error.message, 'error');
    console.error(error);
  }
}

function stopRecording() {
  if (mediaRecorder && mediaRecorder.state !== 'inactive') {
    mediaRecorder.stop();

    // Stop timer
    clearInterval(timerInterval);
    timerInterval = null;

    // Update UI
    startBtn.disabled = false;
    stopBtn.disabled = true;
    selectSourceBtn.disabled = false;
    recordingStatus.classList.add('hidden');
    timerEl.textContent = '00:00';

    showStatus('Recording stopped. Saving...', 'success');
  }
}

function updateTimer() {
  const elapsed = Math.floor((Date.now() - recordingStartTime) / 1000);
  const minutes = Math.floor(elapsed / 60).toString().padStart(2, '0');
  const seconds = (elapsed % 60).toString().padStart(2, '0');
  timerEl.textContent = `${minutes}:${seconds}`;
}

function showStatus(message, type) {
  statusMessage.textContent = message;
  statusMessage.className = `status-message ${type}`;
  statusMessage.classList.remove('hidden');

  setTimeout(() => {
    statusMessage.classList.add('hidden');
  }, 5000);
}

// Handle cleanup on window close
window.addEventListener('beforeunload', () => {
  if (recordingStream) {
    recordingStream.getTracks().forEach(track => track.stop());
  }
});
