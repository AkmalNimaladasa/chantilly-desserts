const form = document.querySelector('#lead-form');

if (form) {
  const interest = form.elements.namedItem('interest');
  const selected = new URLSearchParams(window.location.search).get('interest');
  if ([...interest.options].some(option => option.value === selected)) {
    interest.value = selected;
  }

  form.addEventListener('submit', event => {
    event.preventDefault();
    const data = new FormData(form);
    const fields = {
      Name: 'name',
      'Interested in': 'interest',
      Date: 'date',
      'Quantity / guests': 'quantity',
      'Area / venue': 'location',
      Details: 'details',
    };
    const lines = ['Hi Chantilly! I’d like to make an enquiry.'];
    for (const [label, field] of Object.entries(fields)) {
      const value = data.get(field).trim();
      if (value) lines.push(label + ': ' + value);
    }
    const url = new URL(form.action);
    url.searchParams.set('text', lines.join('\n'));
    window.location.assign(url);
  });
}

const reels = document.querySelectorAll('video[data-src]');
if (reels.length) {
  const motionPreference = window.matchMedia('(prefers-reduced-motion: reduce)');
  const visibleReels = new Set();

  function updateReel(reel) {
    if (!visibleReels.has(reel) || document.hidden || motionPreference.matches) {
      reel.pause();
      return;
    }
    if (!reel.hasAttribute('src')) reel.src = reel.dataset.src;
    reel.play().catch(() => {
      // Playback can be blocked by browser or device preferences.
    });
  }

  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      const reel = entry.target;
      if (entry.isIntersecting) visibleReels.add(reel);
      else visibleReels.delete(reel);
      updateReel(reel);
    }
  }, {threshold: 0.35});

  for (const reel of reels) observer.observe(reel);
  motionPreference.addEventListener('change', () => reels.forEach(updateReel));
  document.addEventListener('visibilitychange', () => reels.forEach(updateReel));
}
