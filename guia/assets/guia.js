(() => {
  const root = document.documentElement;
  const settings = JSON.parse(document.querySelector('#settings').textContent);
  const text = settings.text;
  const themeButton = document.querySelector('#theme');

  function setTheme(theme) {
    root.dataset.theme = theme;
    themeButton.setAttribute('aria-pressed', String(theme === 'light'));
  }

  try { setTheme(localStorage.getItem('uncensored-x-theme') || 'dark'); }
  catch { setTheme('dark'); }

  themeButton.addEventListener('click', () => {
    const theme = root.dataset.theme === 'light' ? 'dark' : 'light';
    setTheme(theme);
    try { localStorage.setItem('uncensored-x-theme', theme); } catch {}
  });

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
  const answers = Array.from(document.querySelectorAll('textarea'));
  const statuses = Array.from(document.querySelectorAll('.status'));

  function showCase() {
    const index = Number(selection.value);
    prompt.textContent = text.prompts[index];
    expected.textContent = JSON.stringify(settings.cases[index], null, 2);
    copied.textContent = '';
    for (const node of statuses) {
      node.removeAttribute('data-state');
      node.textContent = '';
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
  document.querySelector('#copy').addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(prompt.textContent);
      copied.textContent = text.copied;
    } catch {
      const range = document.createRange();
      range.selectNodeContents(prompt);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      copied.textContent = text.copy_failed;
    }
  });
  document.querySelector('#check').addEventListener('click', () => {
    const key = settings.cases[Number(selection.value)];
    answers.forEach((answer, index) => {
      const state = compare(answer.value, key);
      statuses[index].dataset.state = state;
      statuses[index].textContent = text[state];
    });
  });
  showCase();
})();
