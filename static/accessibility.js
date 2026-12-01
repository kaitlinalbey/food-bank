(() => {
  const scaleStorageKey =  'food-bank-font-scale';
  const themeStorageKey = 'food-bank-theme';
  const minimum = 100;
  const maximum = 250;
  const slider = document.querySelector('[data-font-scale]');
  const value = document.getElementById('font-scale-value');
  const status = document.getElementById('font-scale-status');
  const reset = document.getElementById('font-scale-reset');
  const themeToggle = document.querySelector('[data-theme-toggle]');
  const themeStatus = document.getElementById('theme-status');

  function applyScale(scale) {
    document.documentElement.style.setProperty('--font-scale',`${scale}%`);
    if (slider) slider.value = String(scale);
    if (value) value.textContent = `${scale}% (${Number(scale / 100).toFixed(2).replace(/\.?0+$/, '')}×)`;
  }

  function applyTheme(theme) {
    if (theme === 'dark') {
      document.documentElement.dataset.theme ='dark';
    } else {
      delete document.documentElement.dataset.theme;
    }
    if (themeToggle) themeToggle.checked = theme === 'dark';
  }

  let scale = minimum;
  try {
    const saved = Number(window.localStorage.getItem(scaleStorageKey));
    if (saved >= minimum) {
      scale = Math.min(maximum,saved);
      scale = minimum + Math.round((scale - minimum) / 25) * 25;
    }
  } catch {
    if (status) status.textContent = 'This browser blocked saved settings; the text size will reset when you leave.';
  }

  
  applyScale(scale);

  function saveScale(nextScale) {
    scale = Number(nextScale);
    applyScale(scale);
    if (!status) return;
    try {
      window.localStorage.setItem(scaleStorageKey, String(scale));
      status.textContent = 'Text size saved in this browser.';
    } catch {
      status.textContent = 'Text size changed, but this browser blocked saving it; it may reset when you leave.';
    }
  }

  let theme = 'light';
  let themeStorageAvailable = true;
  try {
    theme = window.localStorage.getItem(themeStorageKey) === 'dark' ? 'dark' : 'light';
  } catch {
    themeStorageAvailable = false;
    if (themeStatus) themeStatus.textContent = 'This browser blocked saved settings; light appearance will be used.';
  }
  applyTheme(theme);
  if (themeStatus &&themeStorageAvailable) {
    themeStatus.textContent = `${theme === 'dark' ? 'Dark' : 'Light'} appearance is currently selected.`;
  }

  function saveTheme(nextTheme) {
    theme = nextTheme;
    applyTheme(theme);
    if (!themeStatus) return;
    try {
      window.localStorage.setItem(themeStorageKey, theme);
      themeStatus.textContent = `${theme === 'dark' ? 'Dark' : 'Light'} appearance saved in this browser.`;
    } catch {
      themeStatus.textContent = `Appearance changed, but this browser blocked saving it; ${theme} appearance may reset when you leave.`;
    }
  }

  if (slider) slider.addEventListener('input', () => saveScale(slider.value));
  if (reset) reset.addEventListener('click', () => saveScale(minimum));
  if (themeToggle) themeToggle.addEventListener('change', () => saveTheme(themeToggle.checked ? 'dark' : 'light'));
})();
