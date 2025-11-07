// Bootstrap v5 custom validation
(() => {
  'use strict';
  const forms = document.querySelectorAll('.needs-validation');
  Array.from(forms).forEach(form => {
    form.addEventListener('submit', event => {
      const pwd = form.querySelector('input[name="password"]');
      const confirm = form.querySelector('input[name="confirm"]');
      if (pwd && confirm) {
        confirm.setCustomValidity(pwd.value !== confirm.value ? 'Passwords must match.' : '');
      }
      if (!form.checkValidity()) {
        event.preventDefault();
        event.stopPropagation();
      }
      form.classList.add('was-validated');
    }, false);
  });
})();