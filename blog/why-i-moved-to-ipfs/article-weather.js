(() => {
  const article = document.querySelector('.ipfs-article');
  const control = article && article.querySelector('.ipfs-weather');
  if (!article || !control) return;
  const buttons = [...control.querySelectorAll('[data-weather-choice]')];
  function setWeather(value) {
    if (value !== 'sunny' && value !== 'cloudy') return;
    article.dataset.weather = value;
    buttons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.weatherChoice === value)));
  }
  buttons.forEach(button => button.addEventListener('click', () => setWeather(button.dataset.weatherChoice)));
  setWeather('sunny');
  control.hidden = false;
})();
