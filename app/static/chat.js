console.log("✅ chat.js loaded!");

let chatStarted = false;

function toggleChat() {
  const chatBox = document.getElementById("chat-box");
  chatBox.classList.toggle("hidden");
}

function startChat() {
  const name = document.getElementById("user-name").value.trim();
  const email = document.getElementById("user-email").value.trim();

  if (!name || !email) {
    alert("Please enter your name and email.");
    return;
  }

  chatStarted = true;

  // Hide user info
  document.getElementById("user-info").style.display = "none";

  // Enable input and send
  document.getElementById("user-input").disabled = false;
  document.getElementById("send-btn").disabled = false;

  appendMessage("Bot", `Hello ${name}, how can I help you today?`);
}

function sendMessage() {
  if (!chatStarted) {
    alert("Please start chat with name and email first.");
    return;
  }

  const userInput = document.getElementById("user-input");
  const chatBody = document.getElementById("chat-body");
  const message = userInput.value.trim();
  if (message === "") return;

  appendMessage("You", message);

  fetch(`/get-response/?msg=${encodeURIComponent(message)}`)
    .then(res => res.json())
    .then(data => {
      appendMessage("Bot", data.response);
      chatBody.scrollTop = chatBody.scrollHeight;
    });

  userInput.value = "";
}

function appendMessage(sender, text) {
  const chatBody = document.getElementById("chat-body");
  const msgDiv = document.createElement("div");

  // Add class based on sender
  if (sender === "You") {
    msgDiv.className = "user-message";
  } else {
    msgDiv.className = "bot-message";
  }

  msgDiv.textContent = `${sender}: ${text}`;
  chatBody.appendChild(msgDiv);
  chatBody.scrollTop = chatBody.scrollHeight;
}


document.addEventListener("DOMContentLoaded", function () {
  const userInput = document.getElementById("user-input");

  userInput.addEventListener("keypress", function (event) {
    if (event.key === "Enter") {
      event.preventDefault();
      sendMessage();
    }
  });
});

// Voice recognition
let recognition;
if ('webkitSpeechRecognition' in window) {
  recognition = new webkitSpeechRecognition();
  recognition.continuous = false;
  recognition.lang = 'en-US';
  recognition.interimResults = false;

  recognition.onresult = function (event) {
    const transcript = event.results[0][0].transcript;
    document.getElementById("user-input").value = transcript;
  };

  recognition.onerror = function (event) {
    console.error("Speech recognition error:", event.error);
  };
} else {
  alert("Your browser does not support speech recognition.");
}

// Mic button click event
document.getElementById("mic-btn").addEventListener("click", function () {
  if (recognition) recognition.start();
});

document.addEventListener("DOMContentLoaded", function () {
  document.getElementById("openFormBtn").addEventListener("click", function () {
    document.getElementById("formPopup").style.display = "block";
  });

  document.getElementById("closeFormBtn").addEventListener("click", function () {
    document.getElementById("formPopup").style.display = "none";
  });
});



 document.addEventListener('DOMContentLoaded', function () {
    const sliderImages = document.querySelectorAll('#image-slider .slider-image');
    let currentIndex = 0;
    const totalImages = sliderImages.length;

    function showNextImage() {
      // सबै image बाट active class हटाउने
      sliderImages.forEach(img => img.classList.remove('active'));

      // हालको image लाई active बनाउने
      sliderImages[currentIndex].classList.add('active');

      // next index calculate
      currentIndex = (currentIndex + 1) % totalImages;
    }

    // सुरुमा पहिलो image देखाउने
    showNextImage();

    // हरेक 3 सेकेन्डमा अर्को image देखाउने
    setInterval(showNextImage, 2000);
  });

function setupContactFormValidation() {
  const nameInput = document.getElementById("name");
  const emailInput = document.getElementById("email");
  const messageInput = document.getElementById("message");
  const sendBtn = document.getElementById("sendBtn");
  const errorMsg = document.getElementById("errorMsg");
  const successMsg = document.getElementById("successMsg");
  const form = document.getElementById("contactForm");

  function validateForm() {
    const name = nameInput.value.trim();
    const email = emailInput.value.trim();
    const message = messageInput.value.trim();
    const validEmail = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);

    console.log({ name, email, message, validEmail });

    if (name && validEmail && message) {
      sendBtn.disabled = false;
      errorMsg.style.display = "none";
    } else {
      sendBtn.disabled = true;
      if (email && !validEmail) {
        errorMsg.style.display = "block";
      } else {
        errorMsg.style.display = "none";
      }
    }
  }

  nameInput.addEventListener("input", validateForm);
  emailInput.addEventListener("input", validateForm);
  messageInput.addEventListener("input", validateForm);

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    console.log("Form submitted");
    successMsg.style.display = "block";
    form.reset();
    sendBtn.disabled = true;

    setTimeout(() => {
      successMsg.style.display = "none";
    }, 3000);
  });

  validateForm(); // initial validation call
}

document.addEventListener("DOMContentLoaded", setupContactFormValidation);





// About Us Dropdown functionality
function toggleAboutDropdown() {
  const dropdown = document.getElementById("aboutDropdown");
  dropdown.style.display = dropdown.style.display === "block" ? "none" : "block";
}

// Optional: Close dropdown when clicking outside
document.addEventListener("click", function (event) {
  const aboutDropdown = document.getElementById("aboutDropdown");
  const trigger = event.target.closest("span[onclick='toggleAboutDropdown()']");

  if (!trigger && !event.target.closest("#aboutDropdown")) {
    aboutDropdown.style.display = "none";
  }
});

function toggleDeptDropdown() {
  const dropdown = document.getElementById("deptDropdown");
  dropdown.style.display = dropdown.style.display === "block" ? "none" : "block";
}



// Close the dropdown if clicking outside of it
document.addEventListener("click", function (event) {
  const dropdown = document.getElementById("deptDropdown");
  const trigger = event.target.closest("span[onclick='toggleDeptDropdown()']");
  const insideDropdown = event.target.closest("#deptDropdown");

  if (!trigger && !insideDropdown) {
    dropdown.style.display = "none";
  }
});

// Results Dropdown functionality
function toggleResultsDropdown() {  // Renamed to avoid conflict
  const dropdown = document.getElementById("resultsDropdown");
  dropdown.style.display = dropdown.style.display === "block" ? "none" : "block";
}

// Optional: Close dropdown when clicking outside
document.addEventListener("click", function (event) {
  const resultsDropdown = document.getElementById("resultsDropdown");
  const trigger = event.target.closest("span[onclick='toggleResultsDropdown()']");

  if (!trigger && !event.target.closest("#resultsDropdown")) {
    resultsDropdown.style.display = "none";
  }
});