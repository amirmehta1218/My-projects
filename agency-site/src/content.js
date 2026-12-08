// Everything a visitor reads lives here, so the placeholders are easy to find and swap.
// PLACEHOLDERS to replace before launch: BRAND, CONTACT_EMAIL, FORM_ENDPOINT.

export const BRAND = 'Your Studio'; // PLACEHOLDER: the business has no name yet.
export const CONTACT_EMAIL = ''; // PLACEHOLDER: e.g. hello@yourstudio.com (shown in the footer once set).
// PLACEHOLDER: where the form sends leads. Any service that accepts a JSON POST works
// (for example a Formspree or Basin form URL). Until it is set, the form says it is not connected.
export const FORM_ENDPOINT = '';

export const NAV = [
  { href: '#street', label: 'The street' },
  { href: '#seen', label: 'Getting seen' },
  { href: '#how', label: 'How it works' },
];

export const HERO = {
  title: ['Your business is open.', 'Can anyone see it?'],
  body: 'We build your website with AI in days, not weeks. Then we get it seen on social media, so the people scrolling past actually stop.',
  signDefault: 'Your name',
};

// Sample shops: illustrations of the kind of site we build. Not real clients.
export const SHOPS = [
  {
    id: 'garage',
    name: "Marlow's Garage",
    trade: 'Auto repair',
    tube: 'teal',
    site: { line: 'Honest repairs, done right.', action: 'Book a repair' },
    note: 'Customers book a repair from their phone instead of calling around.',
  },
  {
    id: 'lawn',
    name: 'Green Acre',
    trade: 'Lawn care',
    tube: 'mint',
    site: { line: 'Lawns your street will notice.', action: 'Get a quote' },
    note: 'Neighbours who saw the work can ask for a quote in a minute.',
  },
  {
    id: 'bakery',
    name: 'Corner Rise',
    trade: 'Bakery',
    tube: 'pink',
    site: { line: 'Fresh from 6am. Gone by noon.', action: 'See today’s bakes' },
    note: 'Regulars check what is fresh before they leave the house.',
  },
  {
    id: 'barber',
    name: 'Fade & Co.',
    trade: 'Barbers',
    tube: 'amber',
    site: { line: 'Walk-ins welcome. Or skip the wait.', action: 'Pick a time' },
    note: 'New faces find the chair, see the cuts and pick a time.',
  },
];

export const SEEN = {
  title: 'Every lit window is someone scrolling.',
  body: 'A great site only helps if people find it. We make posts for your social media that show off what you do and send people straight to your new site.',
  posts: [
    { from: 'corner.rise', text: 'Cinnamon knots are out. Six trays, usually gone by ten.', reacts: 'Saved' },
    { from: 'local.eats', text: 'Walked past this place for years. Finally went in.', reacts: 'Shared' },
    { from: 'corner.rise', text: 'Order ahead for Saturday. Link in bio.', reacts: 'Tapped link' },
  ],
};

export const HOW = {
  title: 'How it works',
  steps: [
    {
      title: 'Tell us about your business',
      body: 'A short call or a few messages: what you do, who you serve, and what you want people to do when they find you.',
    },
    {
      title: 'We build your site with AI',
      body: 'Ready in days, not weeks. You look it over, and we change whatever you want changed.',
    },
    {
      title: 'We get it seen',
      body: 'Posts made for your social media that show your work and send people to your new site.',
    },
  ],
};

export const CLOSE = {
  title: 'Ready to switch the sign on?',
  body: 'Tell us your business name and how to reach you. We’ll get back to you about your site.',
};

export const FORM = {
  nameLabel: 'Business name',
  namePlaceholder: 'e.g. Marlow’s Garage',
  contactLabel: 'Phone or email',
  contactPlaceholder: 'So we can reach you',
  submit: 'Light it up',
  sending: 'Sending…',
  sent: (name) => `Got it. ${name ? `${name} is` : 'You’re'} on our list. We’ll be in touch soon.`,
  errors: {
    name: 'Add your business name so we know who you are.',
    contact: 'Add a phone number or email so we can reach you.',
    contactFormat: 'That doesn’t look like a phone number or email. Check it and try again.',
    network: 'That didn’t send. Check your connection and try again.',
    notConnected: 'This form isn’t connected yet, so nothing was sent.',
  },
};
