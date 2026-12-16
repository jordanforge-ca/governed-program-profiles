// Copyright 2026 Jordan Forge
// SPDX-License-Identifier: Apache-2.0
// Progressive enhancement only: copy buttons. All content is readable without JavaScript.
(function () {
  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      var area = document.createElement('textarea');
      area.value = text;
      area.setAttribute('readonly', '');
      area.style.position = 'fixed';
      area.style.opacity = '0';
      document.body.appendChild(area);
      area.select();
      try { document.execCommand('copy') ? resolve() : reject(); } catch (e) { reject(e); }
      document.body.removeChild(area);
    });
  }
  document.addEventListener('click', function (event) {
    var button = event.target.closest('[data-copy]');
    if (!button) return;
    var id = button.getAttribute('data-copy');
    var source = document.getElementById(id);
    var status = document.querySelector('[data-status-for="' + id + '"]');
    if (!source) return;
    var label = button.textContent;
    copyText(source.textContent).then(function () {
      button.textContent = 'Copied';
      button.classList.add('is-copied');
      if (status) status.textContent = 'Copied to the clipboard. Paste it into a new conversation with your assistant.';
      setTimeout(function () { button.textContent = label; button.classList.remove('is-copied'); }, 2500);
    }, function () {
      if (status) status.textContent = 'Copying did not work in this browser. Select the text and copy it instead.';
    });
  });
})();
