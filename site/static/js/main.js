/**
 * NovaDent Studio Novi Sad — Main UI Interactions
 * Mobile drawer, ARIA tabs (Cenovnik & Forma), service filter, auto-select service,
 * dynamic copyright year, and progressive scroll reveal.
 */

const REDUCED_MOTION_QUERY = window.matchMedia('(prefers-reduced-motion: reduce)');

function initDynamicYear() {
  const year = String(new Date().getFullYear());
  document.querySelectorAll('[data-current-year]').forEach((el) => {
    el.textContent = year;
  });
}

function initHeaderScroll() {
  const header = document.querySelector('.site-header');
  if (!header) return;

  const update = () => {
    header.classList.toggle('is-scrolled', window.scrollY > 24);
  };

  update();
  window.addEventListener('scroll', update, { passive: true });
}

function initMobileDrawer() {
  const openBtn = document.getElementById('menu-toggle');
  const closeBtn = document.getElementById('drawer-close');
  const drawer = document.getElementById('mobile-drawer');
  const backdrop = document.getElementById('drawer-backdrop');

  if (!openBtn || !drawer || !backdrop) return;

  const getFocusable = () =>
    Array.from(
      drawer.querySelectorAll(
        'a[href], button:not([disabled]), input:not([disabled]), [tabindex]:not([tabindex="-1"])'
      )
    );

  const openDrawer = () => {
    drawer.classList.add('is-open');
    backdrop.classList.add('is-open');
    drawer.setAttribute('aria-hidden', 'false');
    openBtn.setAttribute('aria-expanded', 'true');
    document.body.classList.add('drawer-open');
    if (closeBtn) closeBtn.focus();
  };

  const closeDrawer = ({ restoreFocus = true } = {}) => {
    if (!drawer.classList.contains('is-open')) return;
    drawer.classList.remove('is-open');
    backdrop.classList.remove('is-open');
    drawer.setAttribute('aria-hidden', 'true');
    openBtn.setAttribute('aria-expanded', 'false');
    document.body.classList.remove('drawer-open');
    if (restoreFocus) openBtn.focus();
  };

  openBtn.addEventListener('click', () => {
    const isExpanded = openBtn.getAttribute('aria-expanded') === 'true';
    if (isExpanded) {
      closeDrawer();
    } else {
      openDrawer();
    }
  });

  if (closeBtn) {
    closeBtn.addEventListener('click', () => closeDrawer());
  }

  backdrop.addEventListener('click', () => closeDrawer());

  drawer.querySelectorAll('a[href]').forEach((link) => {
    link.addEventListener('click', () => closeDrawer({ restoreFocus: false }));
  });

  document.addEventListener('keydown', (event) => {
    if (!drawer.classList.contains('is-open')) return;

    if (event.key === 'Escape') {
      event.preventDefault();
      closeDrawer();
      return;
    }

    if (event.key === 'Tab') {
      const focusable = getFocusable();
      if (focusable.length === 0) return;
      const first = focusable[0];
      const last = focusable[focusable.length - 1];

      if (event.shiftKey && document.activeElement === first) {
        event.preventDefault();
        last.focus();
      } else if (!event.shiftKey && document.activeElement === last) {
        event.preventDefault();
        first.focus();
      }
    }
  });
}

function initServiceFilters() {
  const chips = Array.from(document.querySelectorAll('[data-service-filter]'));
  const cards = Array.from(document.querySelectorAll('[data-service-category]'));
  const liveStatus = document.getElementById('services-filter-status');

  if (chips.length === 0 || cards.length === 0) return;

  chips.forEach((chip) => {
    chip.addEventListener('click', () => {
      const target = chip.getAttribute('data-service-filter') || 'all';
      let visibleCount = 0;

      chips.forEach((c) => {
        c.setAttribute('aria-pressed', String(c === chip));
      });

      cards.forEach((card) => {
        const category = card.getAttribute('data-service-category');
        const show = target === 'all' || category === target;
        card.hidden = !show;
        if (show) visibleCount += 1;
      });

      if (liveStatus) {
        liveStatus.textContent = `Prikazano usluga: ${visibleCount}.`;
      }
    });
  });
}

function initTablist(tablistSelector) {
  const tablists = document.querySelectorAll(tablistSelector);

  tablists.forEach((tablist) => {
    const tabs = Array.from(tablist.querySelectorAll('[role="tab"]'));
    if (tabs.length === 0) return;

    const activateTab = (tab, { focus = false } = {}) => {
      tabs.forEach((t) => {
        const isSelected = t === tab;
        t.setAttribute('aria-selected', String(isSelected));
        t.setAttribute('tabindex', isSelected ? '0' : '-1');

        const panelId = t.getAttribute('aria-controls');
        if (panelId) {
          const panel = document.getElementById(panelId);
          if (panel) {
            panel.hidden = !isSelected;
          }
        }
      });

      if (focus) tab.focus();
    };

    tabs.forEach((tab, index) => {
      tab.addEventListener('click', () => activateTab(tab));

      tab.addEventListener('keydown', (event) => {
        let nextIndex = null;
        if (event.key === 'ArrowRight') {
          nextIndex = (index + 1) % tabs.length;
        } else if (event.key === 'ArrowLeft') {
          nextIndex = (index - 1 + tabs.length) % tabs.length;
        } else if (event.key === 'Home') {
          nextIndex = 0;
        } else if (event.key === 'End') {
          nextIndex = tabs.length - 1;
        }

        if (nextIndex !== null) {
          event.preventDefault();
          activateTab(tabs[nextIndex], { focus: true });
        }
      });
    });
  });
}

function initServiceToBookingBridge() {
  const triggers = document.querySelectorAll('[data-select-service]');
  const serviceSelect = document.getElementById('booking-service');
  const bookingTab = document.getElementById('tab-appointment');
  const bookingSection = document.getElementById('zakazivanje');

  if (triggers.length === 0 || !serviceSelect) return;

  triggers.forEach((trigger) => {
    trigger.addEventListener('click', () => {
      const chosenService = trigger.getAttribute('data-select-service');
      if (!chosenService) return;

      if (bookingTab && bookingTab.getAttribute('aria-selected') !== 'true') {
        bookingTab.click();
      }

      const matchingOption = Array.from(serviceSelect.options).find(
        (opt) => opt.value === chosenService
      );
      if (matchingOption) {
        serviceSelect.value = chosenService;
      }

      if (bookingSection) {
        bookingSection.scrollIntoView({
          behavior: REDUCED_MOTION_QUERY.matches ? 'auto' : 'smooth',
          block: 'start',
        });
      }

      window.setTimeout(() => {
        const nameField = document.getElementById('booking-name');
        if (nameField) {
          nameField.focus({ preventScroll: true });
        }
      }, 360);
    });
  });
}

function initScrollReveal() {
  const items = Array.from(document.querySelectorAll('.reveal-item'));
  if (items.length === 0) return;

  if (REDUCED_MOTION_QUERY.matches || !('IntersectionObserver' in window)) {
    items.forEach((el) => el.classList.add('is-visible'));
    return;
  }

  document.documentElement.classList.add('js-reveal-ready');

  const observer = new IntersectionObserver(
    (entries, obs) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          obs.unobserve(entry.target);
        }
      });
    },
    {
      threshold: 0.12,
      rootMargin: '0px 0px -36px 0px',
    }
  );

  items.forEach((el) => {
    const rect = el.getBoundingClientRect();
    if (rect.top < window.innerHeight * 0.92) {
      el.classList.add('is-visible');
    } else {
      observer.observe(el);
    }
  });
}

document.addEventListener('DOMContentLoaded', () => {
  initDynamicYear();
  initHeaderScroll();
  initMobileDrawer();
  initServiceFilters();
  initTablist('[role="tablist"]');
  initServiceToBookingBridge();
  initScrollReveal();
});
