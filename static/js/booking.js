/**
 * Royal Dental Novi Sad — Booking & Contact Form Controller
 * Connects to POST /api/appointments and POST /api/contact
 * Full client UX validation, loading/error/success states, safe DOM textContent rendering.
 */

const PHONE_REGEX = /^[0-9+\-\s()/.]{6,30}$/;
const EMAIL_REGEX = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

function setFieldError(form, fieldName, message) {
  const input = form.querySelector(`[name="${fieldName}"]`);
  const errorEl = form.querySelector(`[data-error-for="${fieldName}"]`);

  if (input) {
    if (message) {
      input.setAttribute('aria-invalid', 'true');
    } else {
      input.removeAttribute('aria-invalid');
    }
  }

  if (errorEl) {
    errorEl.textContent = message || '';
  }
}

function clearFormErrors(form) {
  form.querySelectorAll('[aria-invalid="true"]').forEach((el) => {
    el.removeAttribute('aria-invalid');
  });
  form.querySelectorAll('[data-error-for]').forEach((el) => {
    el.textContent = '';
  });
}

function renderStatusBanner(bannerEl, { type, message, referenceLabel, referenceId, showPhoneFallback = false }) {
  if (!bannerEl) return;

  bannerEl.className = `form-status form-status--${type}`;
  bannerEl.replaceChildren();

  const mainP = document.createElement('p');
  mainP.textContent = message;
  bannerEl.appendChild(mainP);

  if (referenceId) {
    const refP = document.createElement('p');
    refP.className = 'form-status-ref';
    refP.textContent = `${referenceLabel}: ${referenceId}`;
    bannerEl.appendChild(refP);
  }

  if (showPhoneFallback) {
    const helpP = document.createElement('p');
    helpP.append('Možete nas pozvati direktno na ');
    const phoneLink = document.createElement('a');
    phoneLink.href = 'tel:+38163395432';
    phoneLink.textContent = '063/39-54-32';
    helpP.appendChild(phoneLink);
    helpP.append('.');
    bannerEl.appendChild(helpP);
  }

  bannerEl.hidden = false;
}

function setButtonLoading(button, isLoading, defaultText) {
  if (!button) return;
  const labelEl = button.querySelector('.btn-label');
  button.disabled = isLoading;
  button.setAttribute('aria-busy', String(isLoading));
  button.classList.toggle('is-loading', isLoading);
  if (labelEl) {
    labelEl.textContent = isLoading ? 'Šaljemo...' : defaultText;
  }
}

function validateAppointmentPayload(payload) {
  const errors = {};

  if (!payload.full_name || payload.full_name.length < 2) {
    errors.full_name = 'Unesite ime i prezime (najmanje 2 znaka).';
  } else if (payload.full_name.length > 120) {
    errors.full_name = 'Ime i prezime može imati najviše 120 znakova.';
  }

  if (!payload.phone || !PHONE_REGEX.test(payload.phone)) {
    errors.phone = 'Unesite ispravan broj telefona (npr. 063 395 432).';
  }

  if (payload.email && !EMAIL_REGEX.test(payload.email)) {
    errors.email = 'Unesite ispravnu email adresu ili ostavite polje prazno.';
  }

  if (!payload.service || payload.service.length < 2) {
    errors.service = 'Izaberite željenu uslugu.';
  }

  if (payload.message && payload.message.length > 1500) {
    errors.message = 'Napomena može imati najviše 1500 znakova.';
  }

  if (!payload.consent) {
    errors.consent = 'Potrebna je vaša saglasnost za obradu podataka radi zakazivanja.';
  }

  return errors;
}

function validateContactPayload(payload) {
  const errors = {};

  if (!payload.full_name || payload.full_name.length < 2) {
    errors.full_name = 'Unesite ime i prezime (najmanje 2 znaka).';
  } else if (payload.full_name.length > 120) {
    errors.full_name = 'Ime i prezime može imati najviše 120 znakova.';
  }

  if (!payload.email || !EMAIL_REGEX.test(payload.email)) {
    errors.email = 'Unesite ispravnu email adresu na koju možemo da odgovorimo.';
  }

  if (payload.phone && !PHONE_REGEX.test(payload.phone)) {
    errors.phone = 'Unesite ispravan broj telefona ili ostavite polje prazno.';
  }

  if (!payload.message || payload.message.length < 5) {
    errors.message = 'Unesite poruku (najmanje 5 znakova).';
  } else if (payload.message.length > 2000) {
    errors.message = 'Poruka može imati najviše 2000 znakova.';
  }

  if (!payload.consent) {
    errors.consent = 'Potrebna je vaša saglasnost za obradu podataka.';
  }

  return errors;
}

function focusFirstInvalid(form) {
  const firstInvalid = form.querySelector('[aria-invalid="true"]');
  if (firstInvalid && typeof firstInvalid.focus === 'function') {
    firstInvalid.focus();
  }
}

function bindLiveClear(form) {
  form.querySelectorAll('input, select, textarea').forEach((field) => {
    const evtName = field.type === 'checkbox' || field.tagName === 'SELECT' ? 'change' : 'input';
    field.addEventListener(evtName, () => {
      if (field.getAttribute('aria-invalid') === 'true') {
        setFieldError(form, field.name, '');
      }
    });
  });
}

async function submitJsonForm({
  form,
  endpoint,
  payload,
  validator,
  submitBtn,
  defaultBtnText,
  statusEl,
  referenceKey,
  referenceLabel,
  defaultSuccessMessage,
}) {
  clearFormErrors(form);
  if (statusEl) statusEl.hidden = true;

  const clientErrors = validator(payload);
  if (Object.keys(clientErrors).length > 0) {
    Object.entries(clientErrors).forEach(([field, msg]) => {
      setFieldError(form, field, msg);
    });
    renderStatusBanner(statusEl, {
      type: 'error',
      message: 'Proverite označena polja pre slanja zahteva.',
    });
    focusFirstInvalid(form);
    return;
  }

  setButtonLoading(submitBtn, true, defaultBtnText);

  if (window.location.hostname.endsWith('.github.io')) {
    window.setTimeout(() => {
      setButtonLoading(submitBtn, false, defaultBtnText);
      form.reset();
      const demoPrefix = referenceKey === 'booking_id' ? 'RD-PREVIEW' : 'INQ-PREVIEW';
      const demoCode = `${demoPrefix}-${Math.random().toString(36).slice(2, 8).toUpperCase()}`;
      renderStatusBanner(statusEl, {
        type: 'success',
        message: `${defaultSuccessMessage} (GitHub Pages statički demo prikaz — u punoj FastAPI verziji zahtev se snima u SQLite bazu i šalje mejlom.)`,
        referenceLabel,
        referenceId: demoCode,
      });
    }, 380);
    return;
  }

  try {
    const response = await fetch(endpoint, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Accept: 'application/json',
      },
      body: JSON.stringify(payload),
    });

    let data = null;
    try {
      data = await response.json();
    } catch {
      data = null;
    }

    if (response.ok && data && data.ok !== false) {
      form.reset();
      renderStatusBanner(statusEl, {
        type: 'success',
        message: data.message || defaultSuccessMessage,
        referenceLabel,
        referenceId: data[referenceKey] || '',
      });
      return;
    }

    if (response.status === 422 && data && data.errors && typeof data.errors === 'object') {
      Object.entries(data.errors).forEach(([field, msg]) => {
        setFieldError(form, field, String(msg));
      });
      renderStatusBanner(statusEl, {
        type: 'error',
        message: data.message || 'Proverite označena polja i pokušajte ponovo.',
      });
      focusFirstInvalid(form);
      return;
    }

    if (response.status === 429) {
      renderStatusBanner(statusEl, {
        type: 'error',
        message:
          (data && data.message) ||
          'Poslali ste previše zahteva u kratkom roku. Pokušajte ponovo za nekoliko minuta.',
        showPhoneFallback: true,
      });
      return;
    }

    renderStatusBanner(statusEl, {
      type: 'error',
      message:
        (data && data.message) ||
        'Došlo je do greške pri obradi zahteva. Pokušajte ponovo ili nas pozovite.',
      showPhoneFallback: true,
    });
  } catch {
    renderStatusBanner(statusEl, {
      type: 'error',
      message:
        'Trenutno nismo uspeli da povežemo zahtev sa serverom. Proverite internet vezu ili nas pozovite direktno.',
      showPhoneFallback: true,
    });
  } finally {
    setButtonLoading(submitBtn, false, defaultBtnText);
  }
}

function initAppointmentForm() {
  const form = document.getElementById('appointment-form');
  if (!form) return;

  const submitBtn = document.getElementById('appointment-submit');
  const statusEl = document.getElementById('appointment-status');
  const defaultBtnText = 'Pošaljite zahtev za termin';

  bindLiveClear(form);

  form.addEventListener('submit', (event) => {
    event.preventDefault();

    const fd = new FormData(form);
    const payload = {
      full_name: String(fd.get('full_name') || '').trim(),
      phone: String(fd.get('phone') || '').trim(),
      email: String(fd.get('email') || '').trim(),
      service: String(fd.get('service') || '').trim(),
      preferred_day: String(fd.get('preferred_day') || '').trim(),
      preferred_time: String(fd.get('preferred_time') || '').trim(),
      message: String(fd.get('message') || '').trim(),
      consent: form.querySelector('[name="consent"]')?.checked === true,
      website: String(fd.get('website') || '').trim(),
    };

    submitJsonForm({
      form,
      endpoint: '/api/appointments',
      payload,
      validator: validateAppointmentPayload,
      submitBtn,
      defaultBtnText,
      statusEl,
      referenceKey: 'booking_id',
      referenceLabel: 'Broj zahteva',
      defaultSuccessMessage:
        'Zahtev za zakazivanje je uspešno primljen. Javićemo vam se uskoro radi potvrde termina.',
    });
  });
}

function initContactForm() {
  const form = document.getElementById('contact-form');
  if (!form) return;

  const submitBtn = document.getElementById('contact-submit');
  const statusEl = document.getElementById('contact-status');
  const defaultBtnText = 'Pošaljite poruku';

  bindLiveClear(form);

  form.addEventListener('submit', (event) => {
    event.preventDefault();

    const fd = new FormData(form);
    const payload = {
      full_name: String(fd.get('full_name') || '').trim(),
      phone: String(fd.get('phone') || '').trim(),
      email: String(fd.get('email') || '').trim(),
      message: String(fd.get('message') || '').trim(),
      consent: form.querySelector('[name="consent"]')?.checked === true,
      website: String(fd.get('website') || '').trim(),
    };

    submitJsonForm({
      form,
      endpoint: '/api/contact',
      payload,
      validator: validateContactPayload,
      submitBtn,
      defaultBtnText,
      statusEl,
      referenceKey: 'inquiry_id',
      referenceLabel: 'Broj poruke',
      defaultSuccessMessage:
        'Poruka je uspešno poslata. Odgovorićemo vam u najkraćem roku.',
    });
  });
}

document.addEventListener('DOMContentLoaded', () => {
  initAppointmentForm();
  initContactForm();
});
