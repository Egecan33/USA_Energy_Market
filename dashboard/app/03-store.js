// Reader state in browser storage. Storage can throw or vanish, so every touch goes through
// a guard and the page keeps working from memory for the rest of the visit.
(function () {
  'use strict';

  const KB = window.KB;

  const PROGRESS_KEY = 'kb-progress-v1';
  const THEME_KEY = 'kb-theme-v1';
  const ENERGISED_KEY = 'kb-energised-v1';

  function read(area, key) {
    try {
      return window[area].getItem(key);
    } catch (error) {
      return null;
    }
  }

  function write(area, key, value) {
    try {
      window[area].setItem(key, value);
      return true;
    } catch (error) {
      return false;
    }
  }

  function remove(area, key) {
    try {
      window[area].removeItem(key);
    } catch (error) {
      // Nothing was stored, so nothing is lost.
    }
  }

  function blank() {
    return { v: 1, done: {}, quiz: {} };
  }

  function parse(text) {
    try {
      const value = JSON.parse(text);
      if (!value || typeof value !== 'object' || Array.isArray(value)) return blank();
      return {
        v: 1,
        done: value.done && typeof value.done === 'object' ? value.done : {},
        quiz: value.quiz && typeof value.quiz === 'object' ? value.quiz : {},
      };
    } catch (error) {
      return blank();
    }
  }

  let state = parse(read('localStorage', PROGRESS_KEY));
  let persisted = true;

  function save() {
    persisted = write('localStorage', PROGRESS_KEY, JSON.stringify(state));
    KB.emit('progress');
  }

  KB.progress = {
    get persisted() {
      return persisted;
    },

    isDone(id) {
      return Object.prototype.hasOwnProperty.call(state.done, id);
    },

    setDone(id, done) {
      if (done) state.done[id] = new Date().toISOString().slice(0, 10);
      else delete state.done[id];
      save();
    },

    answer(lessonId, question) {
      const answers = state.quiz[lessonId];
      return answers && Number.isInteger(answers[question]) ? answers[question] : null;
    },

    setAnswer(lessonId, question, choice) {
      if (!state.quiz[lessonId]) state.quiz[lessonId] = {};
      state.quiz[lessonId][question] = choice;
      save();
    },

    clearAnswers(lessonId) {
      delete state.quiz[lessonId];
      save();
    },

    // Counts only lessons still in the curriculum, so a renamed lesson cannot inflate them.
    summary() {
      const { course } = KB.idx;
      const done = course.filter((lesson) => this.isDone(lesson.id));
      const left = course.filter((lesson) => !this.isDone(lesson.id) && lesson.status !== 'plan');
      return {
        total: course.length,
        written: course.filter((lesson) => lesson.status !== 'plan').length,
        done: done.length,
        minutesLeft: left.reduce((sum, lesson) => sum + (Number(lesson.minutes) || 0), 0),
      };
    },

    // The reader's position: the first unfinished written lesson, in course order.
    next() {
      const { course } = KB.idx;
      return course.find((lesson) => lesson.status !== 'plan' && !this.isDone(lesson.id))
        || course.find((lesson) => !this.isDone(lesson.id))
        || null;
    },

    reset() {
      state = blank();
      remove('localStorage', PROGRESS_KEY);
      KB.emit('progress');
    },
  };

  window.addEventListener('storage', (event) => {
    if (event.key === PROGRESS_KEY) {
      state = parse(event.newValue);
      KB.emit('progress');
    }
  });

  let sessionEnergised = false;

  // True once per browser session, even when session storage is blocked.
  KB.firstEnergisation = function firstEnergisation() {
    if (sessionEnergised || read('sessionStorage', ENERGISED_KEY)) return false;
    sessionEnergised = true;
    write('sessionStorage', ENERGISED_KEY, '1');
    return true;
  };

  const THEMES = ['system', 'light', 'dark'];
  let theme = THEMES.includes(read('localStorage', THEME_KEY)) ? read('localStorage', THEME_KEY) : 'system';

  function applyTheme() {
    const root = document.documentElement;
    if (theme === 'system') root.removeAttribute('data-theme');
    else root.setAttribute('data-theme', theme);
  }

  KB.theme = {
    get value() {
      return theme;
    },

    set(next) {
      if (!THEMES.includes(next)) return;
      theme = next;
      if (next === 'system') remove('localStorage', THEME_KEY);
      else write('localStorage', THEME_KEY, next);
      applyTheme();
      KB.emit('theme');
    },
  };

  // Set before the first paint, so a stored theme never flashes the other one.
  applyTheme();
})();
