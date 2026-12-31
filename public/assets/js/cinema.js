const motionPreference = matchMedia('(prefers-reduced-motion: reduce)');
const smallViewport = matchMedia('(max-width: 780px)');
const savesData = () => Boolean(navigator.connection?.saveData);
const filmGroups = new Map();

function syncSound({ audio, soundToggle }) {
  if (!audio) return;
  const enabled = !audio.paused;
  const label = `${enabled ? 'Mute' : 'Play'} ambience: ${audio.dataset.soundName}`;
  soundToggle.setAttribute('aria-pressed', String(enabled));
  soundToggle.setAttribute('aria-label', label);
  soundToggle.title = label;
  soundToggle.querySelector('use').setAttribute('href', enabled ? '#i-sound-on' : '#i-sound-off');
}

function playSound(group) {
  for (const other of filmGroups.values()) {
    if (other !== group) other.audio?.pause();
  }
  const { audio } = group;
  if (!audio.hasAttribute('src')) audio.src = audio.dataset.soundSrc;
  audio.play().catch(() => syncSound(group));
}

function updateFilm(group) {
  const { video, toggle, visible, preference, desktopOnly } = group;
  const automatic = video.hasAttribute('data-film-auto') && !motionPreference.matches &&
    !savesData() && (!desktopOnly || !smallViewport.matches);
  const play = visible && !document.hidden && (preference ?? automatic);
  if (play) {
    if (!video.hasAttribute('src')) video.src = video.dataset.filmSrc;
    video.play().catch(() => syncFilmControls(group));
  } else {
    video.pause();
    video.classList.remove('is-playing');
  }
  if (!visible || document.hidden) group.audio?.pause();
  syncFilmControls(group);
}

function syncFilmControls({ video, toggle }) {
  const playing = !video.paused && !video.ended;
  const label = playing ? 'Pause video' : 'Play video';
  toggle.setAttribute('aria-label', label);
  toggle.title = label;
  toggle.querySelector('use').setAttribute('href', playing ? '#i-pause' : '#i-play');
}

const filmObserver = 'IntersectionObserver' in window ? new IntersectionObserver((entries) => {
  for (const entry of entries) {
    const group = filmGroups.get(entry.target);
    group.visible = entry.isIntersecting;
    updateFilm(group);
  }
}, { threshold: .18, rootMargin: '-70px 0px 0px' }) : null;

for (const element of document.querySelectorAll('[data-film-group]')) {
  const video = element.querySelector('video');
  const toggle = element.querySelector('[data-film-toggle]');
  const audio = element.querySelector('audio');
  const soundToggle = element.querySelector('[data-sound-toggle]');
  const group = { video, toggle, audio, soundToggle, visible: !filmObserver, preference: null, desktopOnly: element.classList.contains('destination-film') };
  filmGroups.set(element, group);
  toggle.hidden = false;
  if (audio && soundToggle) {
    soundToggle.hidden = false;
    soundToggle.addEventListener('click', () => {
      if (audio.paused) playSound(group);
      else audio.pause();
    });
    for (const type of ['play', 'pause', 'error']) {
      audio.addEventListener(type, () => syncSound(group));
    }
  }
  toggle.addEventListener('click', () => {
    group.preference = video.paused;
    updateFilm(group);
  });
  video.addEventListener('playing', () => {
    video.classList.add('is-playing');
    syncFilmControls(group);
  });
  video.addEventListener('pause', () => syncFilmControls(group));
  video.addEventListener('error', () => video.classList.remove('is-playing'));
  filmObserver?.observe(element);
  updateFilm(group);
}

const heroCarousel = document.querySelector('[data-hero-carousel]');
if (heroCarousel) {
  const group = filmGroups.get(heroCarousel);
  const poster = heroCarousel.querySelector('.film-media img');
  const locationLabel = heroCarousel.querySelector('[data-hero-location]');
  const copy = heroCarousel.querySelector('[data-hero-copy]');
  const slides = [
    {
      name: 'Mirissa',
      region: 'South coast',
      copy: 'Palm-lined shores and sheltered bays.',
      poster: '../assets/images/hero/mirissa-coast.webp',
      src: '../assets/images/hero/mirissa-coast.mp4',
      audio: '../assets/audio/mirissa.mp3',
      sound: 'Sea breeze',
    },
    {
      name: 'Ella',
      region: 'Hill country',
      copy: 'Tea hills and the Nine Arches Bridge.',
      poster: '../assets/images/destinations/ella-film.webp',
      src: '../assets/images/destinations/ella-film.mp4',
      audio: '../assets/audio/ella.mp3',
      sound: 'Passing train',
    },
    {
      name: 'Sigiriya',
      region: 'Cultural Triangle',
      copy: 'An ancient fortress above the forest.',
      poster: '../assets/images/destinations/sigiriya-film.webp',
      src: '../assets/images/destinations/sigiriya-film.mp4',
      audio: '../assets/audio/sigiriya.mp3',
      sound: 'Highland wind',
    },
    {
      name: 'Galle',
      region: 'South coast',
      copy: 'Fort walls meet the Indian Ocean.',
      poster: '../assets/images/destinations/galle-film.webp',
      src: '../assets/images/destinations/galle-film.mp4',
      audio: '../assets/audio/galle.mp3',
      sound: 'Waves and gulls',
    },
  ];
  let activeSlide = 0;

  const showSlide = (index) => {
    const slide = slides[index];
    const soundWasOn = !group.audio.paused;
    group.audio.pause();
    group.audio.removeAttribute('src');
    group.audio.load();
    group.audio.dataset.soundSrc = slide.audio;
    group.audio.dataset.soundName = slide.sound;
    if (soundWasOn) playSound(group);
    else syncSound(group);

    group.video.pause();
    group.video.classList.remove('is-playing');
    group.video.removeAttribute('src');
    group.video.load();
    group.video.dataset.filmSrc = slide.src;
    group.preference = null;
    poster.src = slide.poster;
    locationLabel.textContent = `${slide.name} · ${slide.region}`;
    copy.textContent = slide.copy;
    activeSlide = index;
    updateFilm(group);
  };

  heroCarousel.querySelector('[data-hero-prev]').addEventListener('click', () => {
    showSlide((activeSlide - 1 + slides.length) % slides.length);
  });
  heroCarousel.querySelector('[data-hero-next]').addEventListener('click', () => {
    showSlide((activeSlide + 1) % slides.length);
  });
}

const destinationFilm = document.querySelector('.destination-film');
if (destinationFilm) {
  const thumbnail = destinationFilm.querySelector('[data-destination-image]');
  const locationLabel = destinationFilm.querySelector('[data-destination-region]');
  const nameLabel = destinationFilm.querySelector('[data-destination-name]');
  const copy = destinationFilm.querySelector('[data-destination-copy]');
  const link = destinationFilm.querySelector('[data-destination-link]');
  const choices = [...document.querySelectorAll('[data-destination-choice]')];

  for (const choice of choices) {
    choice.addEventListener('click', () => {
      if (choice.getAttribute('aria-pressed') === 'true') return;

      for (const option of choices) option.setAttribute('aria-pressed', String(option === choice));
      thumbnail.src = choice.dataset.poster;
      locationLabel.textContent = choice.dataset.region;
      nameLabel.textContent = choice.dataset.name;
      copy.textContent = choice.dataset.copy;
      link.href = choice.dataset.href;
    });
  }

  let frame = 0;
  const updateParallax = () => {
    frame = 0;
    if (motionPreference.matches || smallViewport.matches) {
      destinationFilm.style.removeProperty('--film-y');
      return;
    }
    const bounds = destinationFilm.getBoundingClientRect();
    const progress = Math.max(-1, Math.min(1, (innerHeight / 2 - bounds.top - bounds.height / 2) / innerHeight));
    destinationFilm.style.setProperty('--film-y', `${progress * 46}px`);
  };
  const schedule = () => {
    if (!frame) frame = requestAnimationFrame(updateParallax);
  };
  document.addEventListener('scroll', schedule, {passive: true});
  window.addEventListener('resize', schedule);
  motionPreference.addEventListener('change', schedule);
  schedule();
}

const updateFilms = () => filmGroups.forEach(updateFilm);
motionPreference.addEventListener('change', updateFilms);
smallViewport.addEventListener('change', updateFilms);
document.addEventListener('visibilitychange', updateFilms);
navigator.connection?.addEventListener('change', updateFilms);

if ('IntersectionObserver' in window && !motionPreference.matches) {
  const reveal = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.classList.add('cinema-revealed');
      reveal.unobserve(entry.target);
    }
  }, { threshold: .15 });
  document.querySelectorAll('[data-cinema-reveal]').forEach((section) => reveal.observe(section));
}

const places = document.getElementById('places');
if (places) {
  const locations = [...places.options].map(({ value, label }) => ({ value, search: `${value} ${label}`.toLowerCase() }));
  document.querySelectorAll('input[list="places"]').forEach((input, index) => {
    const list = document.createElement('div');
    list.id = `place-suggestions-${index}`;
    list.className = 'place-suggestions';
    list.setAttribute('role', 'listbox');
    list.setAttribute('aria-label', 'Suggested locations');
    list.hidden = true;
    const labelText = input.parentElement.querySelector('span');
    labelText.id = `place-label-${index}`;
    input.setAttribute('aria-labelledby', labelText.id);
    input.parentElement.append(list);
    input.removeAttribute('list');
    input.setAttribute('role', 'combobox');
    input.setAttribute('aria-autocomplete', 'list');
    input.setAttribute('aria-controls', list.id);
    input.setAttribute('aria-expanded', 'false');
    input.setAttribute('autocomplete', 'off');
    let active = -1;

    const selectActive = (position) => {
      const options = [...list.children];
      active = position;
      options.forEach((option, optionIndex) => option.setAttribute('aria-selected', String(optionIndex === active)));
      if (active >= 0) {
        input.setAttribute('aria-activedescendant', options[active].id);
        options[active].scrollIntoView({ block: 'nearest' });
      } else {
        input.removeAttribute('aria-activedescendant');
      }
    };

    const close = () => {
      list.hidden = true;
      input.setAttribute('aria-expanded', 'false');
      selectActive(-1);
    };

    const choose = (value) => {
      input.value = value;
      input.dispatchEvent(new Event('change', { bubbles: true }));
      close();
    };

    function show() {
      const query = input.value.trim().toLowerCase();
      const matches = locations.filter(({ search }) => search.includes(query)).slice(0, 5);
      list.replaceChildren(...matches.map(({ value }, optionIndex) => {
        const option = document.createElement('div');
        option.id = `${list.id}-${optionIndex}`;
        option.setAttribute('role', 'option');
        option.textContent = value;
        option.addEventListener('mousedown', (event) => event.preventDefault());
        option.addEventListener('click', () => choose(value));
        return option;
      }));
      if (!matches.length || (matches.length === 1 && matches[0].value === input.value)) {
        close();
        return;
      }
      list.hidden = false;
      input.setAttribute('aria-expanded', 'true');
      selectActive(-1);
    }

    input.addEventListener('focus', show);
    input.addEventListener('input', show);
    input.addEventListener('blur', close);
    input.addEventListener('keydown', (event) => {
      if (event.key === 'Escape') close();
      if (event.key === 'Enter' && !list.hidden && active >= 0) {
        event.preventDefault();
        choose(list.children[active].textContent);
      }
      if (event.key !== 'ArrowDown' && event.key !== 'ArrowUp') return;
      if (list.hidden) show();
      if (list.hidden) return;
      event.preventDefault();
      const direction = event.key === 'ArrowDown' ? 1 : -1;
      const count = list.children.length;
      selectActive(active === -1 ? (direction === 1 ? 0 : count - 1) : (active + direction + count) % count);
    });
  });
}
