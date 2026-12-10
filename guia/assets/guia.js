/* Filtro da tabela dos modelos + laboratório (confere a resposta JSON contra o gabarito, no navegador).
   Os textos e o gabarito vêm do JSON #settings, preenchido por gerar.py. O tema fica no script da página. */
(() => {
  const node = document.querySelector('#settings');
  if (!node) return;
  const settings = JSON.parse(node.textContent);
  const text = settings.text;

  const filters = Array.from(document.querySelectorAll('[data-filter]'));
  const rows = Array.from(document.querySelectorAll('[data-group]'));
  for (const button of filters) {
    button.addEventListener('click', () => {
      for (const peer of filters) peer.setAttribute('aria-pressed', String(peer === button));
      for (const row of rows) {
        row.hidden = button.dataset.filter !== 'all' && button.dataset.filter !== row.dataset.group;
      }
    });
  }

  const selection = document.querySelector('#case');
  const prompt = document.querySelector('#prompt');
  const expected = document.querySelector('#expected');
  const copied = document.querySelector('#copy-status');
  const copyButton = document.querySelector('#copy');
  const checkButton = document.querySelector('#check');
  if (!selection || !prompt || !expected || !copied || !copyButton || !checkButton) return;
  const answers = Array.from(document.querySelectorAll('#laboratorio textarea'));
  const statuses = Array.from(document.querySelectorAll('#laboratorio .status'));

  function showCase() {
    const index = Number(selection.value);
    prompt.textContent = text.prompts[index];
    expected.textContent = JSON.stringify(settings.cases[index], null, 2);
    copied.textContent = '';
    for (const status of statuses) {
      status.removeAttribute('data-state');
      status.textContent = '';
    }
    for (const answer of answers) answer.value = '';
  }

  function compare(value, key) {
    const trimmed = value.trim();
    if (!trimmed) return 'missing';
    const fenced = trimmed.match(/^```(?:json)?\s*([\s\S]+?)\s*```$/i);
    let result;
    try { result = JSON.parse(fenced ? fenced[1] : trimmed); }
    catch { return 'invalid'; }
    if (!result || typeof result !== 'object' || Array.isArray(result)) return 'incorrect';
    if (Object.keys(result).length !== Object.keys(key).length) return 'incorrect';
    return Object.entries(key).every(([name, expectedValue]) =>
      Object.hasOwn(result, name) && result[name] === expectedValue
    ) ? 'correct' : 'incorrect';
  }

  selection.addEventListener('change', showCase);
  copyButton.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(prompt.textContent);
      copied.textContent = text.copied;
    } catch {
      const range = document.createRange();
      range.selectNodeContents(prompt);
      const current = window.getSelection();
      current.removeAllRanges();
      current.addRange(range);
      copied.textContent = text.copy_failed;
    }
  });
  checkButton.addEventListener('click', () => {
    const key = settings.cases[Number(selection.value)];
    answers.forEach((answer, index) => {
      const state = compare(answer.value, key);
      statuses[index].dataset.state = state;
      statuses[index].textContent = text[state];
    });
  });
  showCase();
})();
