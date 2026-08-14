// Triggered when she clicks the button
function launchConfetti() {
  confetti({
    particleCount: 150,
    spread: 90,
    origin: { y: 0.6 },
    colors: ['#D81B60', '#8E24AA', '#AA00FF', '#ffffff']
  });
}

// Automatically shoots a light confetti burst when she opens the website
window.addEventListener('DOMContentLoaded', () => {
  setTimeout(() => {
    confetti({
      particleCount: 80,
      spread: 60,
      origin: { y: 0.7 },
      colors: ['#D81B60', '#8E24AA', '#E6E6FA']
    });
  }, 500);
});