function attach(node, label, value) {
  const button = document.createElement('button');
  button.textContent = label;
  button.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(value);
      button.textContent = 'Скопировано ✓';
    } catch { button.textContent = 'Выделите текст вручную'; }
    setTimeout(() => {button.textContent = label}, 2300);
  });
  node.prepend(button);
}
for (const block of document.querySelectorAll('pre')) {
  attach(block,'Копировать',block.textContent.trimEnd());
}
const template = document.getElementById('yaml');
if (template) attach(document.querySelector('#install'),'Копировать cloud-init',template.textContent);

function revealSection() {
  const section = document.getElementById(location.hash.slice(1));
  if (section instanceof HTMLDetailsElement) section.open = true;
}
revealSection();
window.addEventListener('hashchange', revealSection);
