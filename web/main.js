document.querySelectorAll('button[data-number]').forEach(button => {
  button.addEventListener('click', () => {
    document.getElementById('selection').textContent = 'DEMO-R001-' + button.dataset.number;
  });
});
