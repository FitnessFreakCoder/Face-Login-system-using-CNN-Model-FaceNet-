const video = document.getElementById("video");
const canvas = document.getElementById("canvas");
const statusText = document.getElementById("status");
const scanBox = document.getElementById("scanBox");

// Start webcam
navigator.mediaDevices.getUserMedia({ video: true })
  .then(stream => {
    video.srcObject = stream;
  });

// Auto capture after 4 seconds
setTimeout(() => {
  captureAndUpload();
}, 4000);

function captureAndUpload() {
  canvas.width = video.videoWidth;
  canvas.height = video.videoHeight;

  const ctx = canvas.getContext("2d");
  ctx.drawImage(video, 0, 0);

  const imageData = canvas.toDataURL("image/png");

  // Stop scanning animation
  scanBox.style.display = "none";
  statusText.innerText = "Waiting for approval...";

  // Stop camera
  video.srcObject.getTracks().forEach(track => track.stop());

  // Upload to Flask
  fetch("/upload-face", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ image: imageData })
  });
}
