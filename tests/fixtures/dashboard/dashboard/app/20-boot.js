document.addEventListener('DOMContentLoaded', () => {
  window.KB.data = JSON.parse(document.getElementById('kb-data').textContent);
  window.KB.note = '</script> stays inside this string';
});
