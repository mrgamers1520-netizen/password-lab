const copyBtn = document.getElementById("copyBtn");
const passwordField = document.getElementById("passwordField");

copyBtn.addEventListener("click", function () {
  if (passwordField.value === "") {
    return;
  }
  navigator.clipboard.writeText(passwordField.value);
  copyBtn.textContent = "✅";
  setTimeout(function () {
    copyBtn.textContent = "📋";
  }, 1500);
});
