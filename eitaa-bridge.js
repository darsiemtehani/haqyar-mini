/* Eitaa Web App SDK adapter. SDK is optional outside Eitaa. */
(function () {
  'use strict';
  const getWebApp = () => {
    try { return window.Eitaa && window.Eitaa.WebApp ? window.Eitaa.WebApp : null; }
    catch (_) { return null; }
  };
  const applyTheme = () => {
    const app = getWebApp();
    if (!app) return;
    try {
      const p = app.themeParams || {};
      const root = document.documentElement;
      if (p.bg_color) root.style.setProperty('--bg', p.bg_color);
      if (p.text_color) root.style.setProperty('--ink', p.text_color);
      if (p.hint_color) root.style.setProperty('--muted', p.hint_color);
      if (p.button_color) root.style.setProperty('--green', p.button_color);
      if (p.secondary_bg_color) root.style.setProperty('--card', p.secondary_bg_color);
      if (app.colorScheme === 'dark') document.body.classList.add('dark');
      else if (app.colorScheme === 'light') document.body.classList.remove('dark');
    } catch (err) { console.warn('Eitaa theme integration:', err); }
  };
  const ready = () => {
    const app = getWebApp();
    if (!app) return;
    try {
      applyTheme();
      if (typeof app.expand === 'function') app.expand();
      if (typeof app.ready === 'function') app.ready();
    } catch (err) { console.warn('Eitaa SDK initialization:', err); }
  };
  window.HaqyarEitaa = Object.freeze({
    isAvailable: () => !!getWebApp(),
    getInitData: () => {
      const app = getWebApp();
      return app && typeof app.initData === 'string' ? app.initData : '';
    },
    getPlatform: () => {
      const app = getWebApp();
      return app && typeof app.platform === 'string' ? app.platform : 'browser';
    },
    getVersion: () => {
      const app = getWebApp();
      return app && typeof app.version === 'string' ? app.version : '';
    },
    openExternal: (url) => {
      const app = getWebApp();
      if (!app || typeof app.openLink !== 'function') {
        window.open(url, '_blank', 'noopener,noreferrer');
        return;
      }
      try { app.openLink(url); }
      catch (err) { console.warn('Could not open external link:', err); }
    }
  });
  if (document.readyState === 'complete') ready();
  else window.addEventListener('load', ready, { once: true });
})();
