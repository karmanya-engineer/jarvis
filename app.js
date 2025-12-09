// Optimized voice processing with Web Workers
class VoiceProcessor {
  constructor() {
    this.worker = new Worker('voice-worker.js');
    this.worker.onmessage = this.handleWorkerResponse;
  }

  processAudio(audioData) {
    this.worker.postMessage({
      command: 'process',
      audioData
    });
  }
}

// Optimized conversation rendering
class ChatInterface {
  constructor() {
    this.messageCache = new Map();
    this.observer = new IntersectionObserver(this.lazyLoadMessages, {
      threshold: 0.1
    });
  }

  addMessage(message) {
    const messageElement = this.createMessageElement(message);
    this.observer.observe(messageElement);
    this.messageCache.set(message.id, messageElement);
  }

  lazyLoadMessages(entries) {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const messageId = entry.target.dataset.id;
        this.loadFullMessage(messageId);
      }
    });
  }
}