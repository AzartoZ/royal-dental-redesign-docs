/**
 * NovaDent Studio Novi Sad — 3D Dental Centerpiece & Tactile Depth Motion
 * - Smooth VP9 alpha WebM loop with instant WebP LCP poster
 * - Interactive 3D Inspection mode (drag-to-rotate 360° pointer scrubbing + stage 3D tilt + keyboard arrows)
 * - Subtle desktop-only parallax on floating Hero glass cards
 * - Tactile .card-3d perspective tilt (±5deg) + champagne specular highlight
 * - Strict prefers-reduced-motion & fine-pointer guards
 */

const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
const finePointerQuery = window.matchMedia('(hover: hover) and (pointer: fine)');

function clamp(value, min, max) {
  return Math.min(Math.max(value, min), max);
}

function initHero3DStage() {
  const stage = document.getElementById('hero-3d-stage');
  const mediaWrap = document.getElementById('hero-3d-media');
  const video = document.getElementById('hero-3d-video');
  const controlsWrap = document.getElementById('hero-3d-controls');
  const toggleBtn = document.getElementById('toggle-3d-interactive');
  const toggleLabel = document.getElementById('toggle-3d-label');
  const hintBox = document.getElementById('hero-3d-hint');
  const angleReadout = document.getElementById('hero-3d-angle');

  if (!stage || !mediaWrap || !video) return;

  if (prefersReducedMotion.matches) {
    video.pause();
    if (controlsWrap) controlsWrap.hidden = true;
    if (toggleBtn) toggleBtn.hidden = true;
    return;
  }

  let isVideoReady = false;
  let isInteractive = false;
  let isDragging = false;
  let startX = 0;
  let startY = 0;
  let startTime = 0;
  let videoDuration = 0;

  const markVideoReady = () => {
    if (Number.isFinite(video.duration) && video.duration > 0) {
      videoDuration = video.duration;
    }
    if (video.readyState < 2 || videoDuration <= 0) {
      return;
    }
    isVideoReady = true;
    video.classList.add('is-ready');
    stage.classList.add('is-video-ready');
    if (controlsWrap) controlsWrap.hidden = false;
    if (toggleBtn) toggleBtn.hidden = false;
  };

  if (video.readyState >= 2 && Number.isFinite(video.duration) && video.duration > 0) {
    markVideoReady();
  } else {
    video.addEventListener('canplay', markVideoReady);
    video.addEventListener('loadedmetadata', markVideoReady);
  }

  const playSafe = () => {
    const promise = video.play();
    if (promise && typeof promise.catch === 'function') {
      promise.catch(() => {
        // Autoplay blocked — poster remains crisp and visible
      });
    }
  };

  playSafe();

  const updateAngleReadout = () => {
    if (!angleReadout || !videoDuration) return;
    const normalized = ((video.currentTime % videoDuration) + videoDuration) % videoDuration;
    const deg = Math.round((normalized / videoDuration) * 360) % 360;
    angleReadout.textContent = `${deg}°`;
  };

  const setScrubTime = (seconds) => {
    if (!videoDuration) return;
    const wrapped = ((seconds % videoDuration) + videoDuration) % videoDuration;
    try {
      video.currentTime = wrapped;
    } catch {
      // Ignore seek before metadata ready
    }
    updateAngleReadout();
  };

  const resetStageTilt = () => {
    mediaWrap.style.setProperty('--stage-rx', '0deg');
    mediaWrap.style.setProperty('--stage-ry', '0deg');
  };

  const setInteractiveMode = (enabled) => {
    if (enabled && !isVideoReady) return;
    isInteractive = enabled;
    stage.classList.toggle('is-interactive', enabled);

    if (toggleBtn) {
      toggleBtn.setAttribute('aria-pressed', String(enabled));
    }
    if (toggleLabel) {
      toggleLabel.textContent = enabled
        ? 'Nastavi automatsku rotaciju'
        : 'Interaktivni 3D pregled';
    }
    if (hintBox) {
      hintBox.hidden = !enabled;
    }

    if (enabled) {
      video.pause();
      if (Number.isFinite(video.duration) && video.duration > 0) {
        videoDuration = video.duration;
      }
      updateAngleReadout();
      stage.setAttribute('tabindex', '0');
    } else {
      isDragging = false;
      stage.classList.remove('is-dragging');
      stage.removeAttribute('tabindex');
      resetStageTilt();
      playSafe();
    }
  };

  if (toggleBtn) {
    toggleBtn.addEventListener('click', () => {
      setInteractiveMode(!isInteractive);
    });
  }

  stage.addEventListener('pointerdown', (event) => {
    if (!isInteractive) return;
    isDragging = true;
    startX = event.clientX;
    startY = event.clientY;
    startTime = video.currentTime || 0;
    stage.classList.add('is-dragging');
    if (typeof stage.setPointerCapture === 'function') {
      try {
        stage.setPointerCapture(event.pointerId);
      } catch {
        // Pointer capture optional
      }
    }
  });

  stage.addEventListener('pointermove', (event) => {
    if (!isInteractive) return;

    const rect = stage.getBoundingClientRect();
    const relX = (event.clientX - rect.left) / rect.width - 0.5;
    const relY = (event.clientY - rect.top) / rect.height - 0.5;

    if (isDragging) {
      const dx = event.clientX - startX;
      const dy = event.clientY - startY;
      // Full 360° scrub per ~280px drag
      const deltaSeconds = (dx / 280) * videoDuration;
      setScrubTime(startTime + deltaSeconds);

      const tiltX = clamp(-dy * 0.06, -8, 8);
      const tiltY = clamp(relX * 10, -7, 7);
      mediaWrap.style.setProperty('--stage-rx', `${tiltX.toFixed(2)}deg`);
      mediaWrap.style.setProperty('--stage-ry', `${tiltY.toFixed(2)}deg`);
    } else if (finePointerQuery.matches) {
      const tiltX = clamp(-relY * 10, -5, 5);
      const tiltY = clamp(relX * 10, -5, 5);
      mediaWrap.style.setProperty('--stage-rx', `${tiltX.toFixed(2)}deg`);
      mediaWrap.style.setProperty('--stage-ry', `${tiltY.toFixed(2)}deg`);
    }
  });

  const endDrag = (event) => {
    if (!isDragging) return;
    isDragging = false;
    stage.classList.remove('is-dragging');
    if (event && typeof stage.releasePointerCapture === 'function') {
      try {
        stage.releasePointerCapture(event.pointerId);
      } catch {
        // Ignore if not captured
      }
    }
    resetStageTilt();
  };

  stage.addEventListener('pointerup', endDrag);
  stage.addEventListener('pointercancel', endDrag);
  stage.addEventListener('pointerleave', () => {
    if (!isDragging) resetStageTilt();
  });

  // Keyboard 360° rotation support when stage is focused in interactive mode
  stage.addEventListener('keydown', (event) => {
    if (!isInteractive) return;
    const step = videoDuration / 30; // 12° per keypress
    if (event.key === 'ArrowRight') {
      event.preventDefault();
      setScrubTime((video.currentTime || 0) + step);
    } else if (event.key === 'ArrowLeft') {
      event.preventDefault();
      setScrubTime((video.currentTime || 0) - step);
    }
  });

  // Pause video when scrolled completely out of view to save GPU/battery
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (isInteractive) return;
          if (entry.isIntersecting) {
            playSafe();
          } else {
            video.pause();
          }
        });
      },
      { threshold: 0.05 }
    );
    observer.observe(stage);
  }
}

function initHeroFloatingParallax() {
  if (prefersReducedMotion.matches || !finePointerQuery.matches) return;

  const hero = document.getElementById('hero');
  const floatCards = Array.from(document.querySelectorAll('.hero-float-card'));
  if (!hero || floatCards.length === 0) return;

  let targetX = 0;
  let targetY = 0;
  let currentX = 0;
  let currentY = 0;
  let rafId = null;

  const animate = () => {
    currentX += (targetX - currentX) * 0.08;
    currentY += (targetY - currentY) * 0.08;

    floatCards.forEach((card) => {
      const depth = Number.parseFloat(card.getAttribute('data-depth') || '1');
      const px = clamp(currentX * 8 * depth, -10, 10);
      const py = clamp(currentY * 8 * depth, -10, 10);
      card.style.setProperty('--px', `${px.toFixed(2)}px`);
      card.style.setProperty('--py', `${py.toFixed(2)}px`);
    });

    if (Math.abs(targetX - currentX) > 0.005 || Math.abs(targetY - currentY) > 0.005) {
      rafId = window.requestAnimationFrame(animate);
    } else {
      rafId = null;
    }
  };

  hero.addEventListener('pointermove', (event) => {
    if (window.innerWidth < 1024) return;
    const rect = hero.getBoundingClientRect();
    targetX = ((event.clientX - rect.left) / rect.width - 0.5) * 2;
    targetY = ((event.clientY - rect.top) / rect.height - 0.5) * 2;
    if (!rafId) {
      rafId = window.requestAnimationFrame(animate);
    }
  });

  hero.addEventListener('pointerleave', () => {
    targetX = 0;
    targetY = 0;
    if (!rafId) {
      rafId = window.requestAnimationFrame(animate);
    }
  });
}

function initCard3DTilt() {
  if (prefersReducedMotion.matches || !finePointerQuery.matches) return;

  const cards = document.querySelectorAll('.card-3d');
  if (cards.length === 0) return;

  const maxTilt = 5;

  cards.forEach((card) => {
    let rafId = null;

    card.addEventListener('pointermove', (event) => {
      const rect = card.getBoundingClientRect();
      const relX = clamp((event.clientX - rect.left) / rect.width, 0, 1);
      const relY = clamp((event.clientY - rect.top) / rect.height, 0, 1);

      const rotateY = (relX - 0.5) * (maxTilt * 2);
      const rotateX = (0.5 - relY) * (maxTilt * 2);

      if (rafId) window.cancelAnimationFrame(rafId);
      rafId = window.requestAnimationFrame(() => {
        card.style.setProperty('--rx', `${rotateX.toFixed(2)}deg`);
        card.style.setProperty('--ry', `${rotateY.toFixed(2)}deg`);
        card.style.setProperty('--mx', `${(relX * 100).toFixed(1)}%`);
        card.style.setProperty('--my', `${(relY * 100).toFixed(1)}%`);
        rafId = null;
      });
    });

    card.addEventListener('pointerleave', () => {
      if (rafId) {
        window.cancelAnimationFrame(rafId);
        rafId = null;
      }
      card.style.setProperty('--rx', '0deg');
      card.style.setProperty('--ry', '0deg');
    });
  });
}

document.addEventListener('DOMContentLoaded', () => {
  initHero3DStage();
  initHeroFloatingParallax();
  initCard3DTilt();
});
