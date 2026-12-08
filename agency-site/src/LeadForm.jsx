import { useState } from 'react';
import Magnet from './reactbits/Magnet.jsx';
import { FORM, FORM_ENDPOINT } from './content.js';
import { Icon } from './Icon.jsx';

const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const PHONE = /^[+()\d\s.-]{7,}$/;

function validate(name, contact) {
  const errors = {};
  if (!name.trim()) errors.name = FORM.errors.name;
  const c = contact.trim();
  if (!c) errors.contact = FORM.errors.contact;
  else if (!EMAIL.test(c) && !(PHONE.test(c) && c.replace(/\D/g, '').length >= 7)) {
    errors.contact = FORM.errors.contactFormat;
  }
  return errors;
}

// The business name is shared with the hero sign, so typing here lights it up.
export function LeadForm({ id, name, setName, headingLevel = 2 }) {
  const [contact, setContact] = useState('');
  const [errors, setErrors] = useState({});
  const [status, setStatus] = useState('idle'); // idle | sending | sent | error
  const [message, setMessage] = useState('');
  const Heading = `h${headingLevel}`;

  async function onSubmit(event) {
    event.preventDefault();
    const found = validate(name, contact);
    setErrors(found);
    if (Object.keys(found).length) {
      document.getElementById(found.name ? `${id}-name` : `${id}-contact`)?.focus();
      return;
    }
    if (!FORM_ENDPOINT) {
      setStatus('error');
      setMessage(FORM.errors.notConnected);
      return;
    }
    setStatus('sending');
    setMessage('');
    try {
      const response = await fetch(FORM_ENDPOINT, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ business: name.trim(), contact: contact.trim() }),
      });
      if (!response.ok) throw new Error(String(response.status));
      setStatus('sent');
      setMessage(FORM.sent(name.trim()));
    } catch {
      setStatus('error');
      setMessage(FORM.errors.network);
    }
  }

  if (status === 'sent') {
    return (
      <div className="lead-form lead-form--sent" role="status">
        <Icon name="check" className="icon icon--big" />
        <p>{message}</p>
      </div>
    );
  }

  return (
    <form className="lead-form" id={id} onSubmit={onSubmit} noValidate aria-labelledby={`${id}-title`}>
      <Heading className="lead-form__title" id={`${id}-title`}>
        Put your name on the sign
      </Heading>
      <div className="field">
        <label htmlFor={`${id}-name`}>{FORM.nameLabel}</label>
        <input
          id={`${id}-name`}
          name="business"
          autoComplete="organization"
          placeholder={FORM.namePlaceholder}
          value={name}
          maxLength={60}
          onChange={(e) => {
            setName(e.target.value);
            if (errors.name) setErrors((prev) => ({ ...prev, name: undefined }));
          }}
          aria-invalid={errors.name ? 'true' : undefined}
          aria-describedby={errors.name ? `${id}-name-error` : undefined}
        />
        {errors.name ? (
          <p className="field__error" id={`${id}-name-error`}>
            {errors.name}
          </p>
        ) : null}
      </div>
      <div className="field">
        <label htmlFor={`${id}-contact`}>{FORM.contactLabel}</label>
        <input
          id={`${id}-contact`}
          name="contact"
          autoComplete="email"
          inputMode="email"
          placeholder={FORM.contactPlaceholder}
          value={contact}
          maxLength={120}
          onChange={(e) => {
            setContact(e.target.value);
            if (errors.contact) setErrors((prev) => ({ ...prev, contact: undefined }));
          }}
          aria-invalid={errors.contact ? 'true' : undefined}
          aria-describedby={errors.contact ? `${id}-contact-error` : undefined}
        />
        {errors.contact ? (
          <p className="field__error" id={`${id}-contact-error`}>
            {errors.contact}
          </p>
        ) : null}
      </div>
      <Magnet padding={40} magnetStrength={4} wrapperClassName="lead-form__magnet">
        <button className="door-plaque" type="submit" disabled={status === 'sending'}>
          {status === 'sending' ? FORM.sending : FORM.submit}
        </button>
      </Magnet>
      {status === 'error' ? (
        <p className="lead-form__notice" role="alert">
          <Icon name="alert" />
          {message}
        </p>
      ) : null}
    </form>
  );
}
