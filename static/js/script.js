document.addEventListener('DOMContentLoaded', () => {
  const alerts = document.querySelectorAll('.alert');
  alerts.forEach(alert => {
    setTimeout(() => {
      alert.style.transition = 'opacity .5s ease';
      alert.style.opacity = '0';
      setTimeout(() => alert.remove(), 500);
    }, 5000);
  });

  document.querySelectorAll('input[name="documento"]').forEach(input => {
    input.addEventListener('input', () => {
      input.value = input.value.replace(/\D/g, '');
    });
  });

  const telInput = document.querySelector('input[name="telefono"]');
  if (telInput) {
    telInput.addEventListener('input', () => {
      telInput.value = telInput.value.replace(/\D/g, '');
    });
  }
});
