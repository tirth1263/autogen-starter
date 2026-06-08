const copyButtons = document.querySelectorAll("[data-copy-target]");

copyButtons.forEach((button) => {
  button.addEventListener("click", async () => {
    const targetId = button.getAttribute("data-copy-target");
    const target = document.getElementById(targetId);

    if (!target) {
      return;
    }

    await navigator.clipboard.writeText(target.innerText.trim());
    button.setAttribute("aria-label", "Copied");

    window.setTimeout(() => {
      const label = button.dataset.copyTarget.includes("clone")
        ? "Copy clone commands"
        : button.dataset.copyTarget.includes("env")
          ? "Copy env commands"
          : "Copy run command";
      button.setAttribute("aria-label", label);
    }, 1200);
  });
});

if (window.lucide) {
  window.lucide.createIcons();
}
