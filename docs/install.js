const guide = document.querySelector("#guide");
const button = document.querySelector("#copy");
const hint = document.querySelector("#hint");
const prompt = document.querySelector("#prompt");

prompt.value = `Download the Syncretic Mind installation guide at ${guide.href} as raw text (for example, with curl), read the full text, and follow it to install the skills and set up my private second brain.`;
button.hidden = false;
hint.textContent = "Paste the setup prompt into Codex or Claude Code.";

button.addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(prompt.value);
    hint.textContent = "Prompt copied. Paste it into Codex or Claude Code.";
  } catch {
    document.querySelector("#manual").hidden = false;
    hint.textContent = "Select and copy the prompt below.";
    prompt.focus();
    prompt.select();
  }
});
