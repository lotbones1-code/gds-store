/* GameDealShop — navigation, gallery, FAQ accordion, checkout form */
(function () {
  'use strict';

  var doc = document;
  var root = doc.documentElement;
  root.classList.add('js');

  /* Header shadow on scroll */
  var header = doc.querySelector('.site-header');
  function onScroll() {
    if (!header) return;
    header.classList.toggle('scrolled', window.scrollY > 8);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* Mobile navigation */
  var toggle = doc.querySelector('.nav-toggle');
  var mobileNav = doc.getElementById('mobile-nav');
  var iconOpen = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>';
  var iconClose = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>';

  function setNav(open) {
    if (!toggle || !mobileNav) return;
    toggle.setAttribute('aria-expanded', String(open));
    mobileNav.hidden = !open;
    doc.body.classList.toggle('nav-open', open);
    toggle.innerHTML = open ? iconClose : iconOpen;
    toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  }
  if (toggle && mobileNav) {
    toggle.innerHTML = iconOpen;
    toggle.addEventListener('click', function () {
      setNav(toggle.getAttribute('aria-expanded') !== 'true');
    });
    mobileNav.addEventListener('click', function (e) {
      if (e.target.closest('a')) setNav(false);
    });
    doc.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
        setNav(false);
        toggle.focus();
      }
    });
    window.addEventListener('resize', function () {
      if (window.innerWidth > 900) setNav(false);
    });
  }

  /* Product gallery thumbnails */
  var galleryMain = doc.querySelector('[data-gallery-main]');
  var galleryCap = doc.getElementById('gallery-cap');
  var thumbs = doc.querySelectorAll('[data-gallery-thumb]');
  if (galleryMain && thumbs.length) {
    thumbs.forEach(function (thumb) {
      thumb.addEventListener('click', function () {
        var src = thumb.getAttribute('data-src');
        var alt = thumb.getAttribute('data-alt') || '';
        if (!src) return;
        galleryMain.src = src;
        galleryMain.alt = alt;
        if (galleryCap && thumb.getAttribute('data-caption')) {
          galleryCap.textContent = thumb.getAttribute('data-caption');
        }
        thumbs.forEach(function (t) { t.setAttribute('aria-pressed', 'false'); });
        thumb.setAttribute('aria-pressed', 'true');
      });
    });
  }

  /* FAQ accordion */
  var faqButtons = doc.querySelectorAll('.faq-q');
  faqButtons.forEach(function (btn) {
    btn.addEventListener('click', function () {
      var panel = doc.getElementById(btn.getAttribute('aria-controls'));
      var open = btn.getAttribute('aria-expanded') === 'true';
      btn.setAttribute('aria-expanded', String(!open));
      if (panel) panel.hidden = open;
    });
  });

  /* Checkout */
  var form = doc.getElementById('order-form');
  if (form) {
    var select = doc.getElementById('product');
    var summaryName = doc.getElementById('summary-name');
    var summaryMeta = doc.getElementById('summary-meta');
    var summaryThumb = doc.getElementById('summary-thumb');
    var summaryList = doc.getElementById('summary-list');
    var summaryDiscount = doc.getElementById('summary-discount');
    var summaryTotal = doc.getElementById('summary-total');
    var layout = doc.querySelector('.checkout-layout');
    var confirmation = doc.getElementById('confirmation');

    function money(n) {
      return '$' + Number(n).toFixed(2);
    }

    function selectedOption() {
      return select && select.options[select.selectedIndex];
    }

    function updateSummary() {
      var opt = selectedOption();
      if (!opt || !opt.value) return;
      var name = opt.getAttribute('data-name');
      var price = parseFloat(opt.getAttribute('data-price'));
      var list = parseFloat(opt.getAttribute('data-list'));
      var meta = opt.getAttribute('data-meta');
      var img = opt.getAttribute('data-image');
      if (summaryName) summaryName.textContent = name;
      if (summaryMeta) summaryMeta.textContent = meta + ' · Open-box / like new, tested, complete';
      if (summaryList) summaryList.textContent = money(list);
      if (summaryDiscount) summaryDiscount.textContent = '−' + money(list - price);
      if (summaryTotal) summaryTotal.textContent = money(price);
      if (summaryThumb) {
        if (img) {
          summaryThumb.classList.remove('empty');
          summaryThumb.innerHTML = '<img src="' + img + '" alt="" width="74" height="74">';
        } else {
          summaryThumb.classList.add('empty');
          summaryThumb.innerHTML = '<span>Xbox</span>';
        }
      }
    }

    if (select) {
      var params = new URLSearchParams(window.location.search);
      var requested = params.get('product');
      if (requested) {
        var match = Array.prototype.filter.call(select.options, function (o) { return o.value === requested; })[0];
        if (match) select.value = requested;
      }
      select.addEventListener('change', updateSummary);
      updateSummary();
    }

    var emailRe = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
    var zipRe = /^\d{5}(-\d{4})?$/;

    function fieldWrap(input) {
      return input.closest('.field');
    }

    function setError(input, message) {
      var wrap = fieldWrap(input);
      if (!wrap) return;
      wrap.classList.add('has-error');
      input.setAttribute('aria-invalid', 'true');
      var err = wrap.querySelector('.field-error');
      if (err) err.textContent = message;
    }

    function clearError(input) {
      var wrap = fieldWrap(input);
      if (!wrap) return;
      wrap.classList.remove('has-error');
      input.removeAttribute('aria-invalid');
    }

    var inputs = form.querySelectorAll('input[required], select[required]');
    inputs.forEach(function (input) {
      input.addEventListener('input', function () {
        if (input.type === 'radio') {
          var group = form.querySelectorAll('input[name="' + input.name + '"]');
          group.forEach(function (g) { clearError(g); });
          var cryptoError = doc.getElementById('crypto-error');
          if (cryptoError) cryptoError.style.display = 'none';
        } else {
          clearError(input);
        }
      });
      input.addEventListener('change', function () {
        clearError(input);
        if (input.type === 'radio') {
          var cryptoError = doc.getElementById('crypto-error');
          if (cryptoError) cryptoError.style.display = 'none';
        }
      });
    });

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var valid = true;
      var firstInvalid = null;

      function check(input, message, custom) {
        var ok = custom ? custom(input.value.trim()) : input.value.trim().length > 0;
        if (!ok) {
          setError(input, message);
          valid = false;
          if (!firstInvalid) firstInvalid = input;
        } else {
          clearError(input);
        }
      }

      var name = form.querySelector('#name');
      var email = form.querySelector('#email');
      var street = form.querySelector('#street');
      var city = form.querySelector('#city');
      var state = form.querySelector('#state');
      var zip = form.querySelector('#zip');

      check(name, 'Enter your full name.', function (v) { return v.length >= 2; });
      check(email, 'Enter a valid email address.', function (v) { return emailRe.test(v); });
      check(street, 'Enter your street address.');
      check(city, 'Enter your city.');
      check(state, 'Enter your state.');
      check(zip, 'Enter a 5-digit ZIP code.', function (v) { return zipRe.test(v); });
      if (select) check(select, 'Choose a console.');

      var crypto = form.querySelector('input[name="crypto"]:checked');
      var cryptoError = doc.getElementById('crypto-error');
      if (!crypto) {
        valid = false;
        if (cryptoError) {
          cryptoError.style.display = 'block';
          cryptoError.textContent = 'Choose how you want to pay.';
        }
        if (!firstInvalid) firstInvalid = form.querySelector('input[name="crypto"]');
      } else if (cryptoError) {
        cryptoError.style.display = 'none';
      }

      if (!valid) {
        if (firstInvalid) {
          firstInvalid.focus();
          firstInvalid.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }
        return;
      }

      var opt = selectedOption();
      var order = 'GDS-' + String(Math.floor(10000 + Math.random() * 89999));
      var emailValue = email.value.trim();
      var coinLabel = crypto.getAttribute('data-label') || crypto.value;

      doc.getElementById('confirm-order').textContent = order;
      doc.getElementById('confirm-product').textContent = opt.getAttribute('data-name');
      doc.getElementById('confirm-total').textContent = money(parseFloat(opt.getAttribute('data-price')));
      doc.getElementById('confirm-pay').textContent = coinLabel;
      doc.getElementById('confirm-email').textContent = emailValue;

      if (layout) layout.hidden = true;
      var checkoutHero = doc.getElementById('checkout-hero');
      if (checkoutHero) checkoutHero.hidden = true;
      if (confirmation) {
        confirmation.hidden = false;
        window.scrollTo({ top: 0, behavior: 'smooth' });
        var heading = confirmation.querySelector('h1, h2');
        if (heading) {
          heading.setAttribute('tabindex', '-1');
          heading.focus({ preventScroll: true });
        }
      }
    });
  }

  /* Reveal on scroll */
  var reveals = doc.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && reveals.length) {
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('in');
          observer.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    reveals.forEach(function (el) { observer.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('in'); });
  }
})();
