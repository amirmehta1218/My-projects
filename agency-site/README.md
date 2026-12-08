# Agency site: "Main Street at night"

A one-page site for a business that builds websites with AI and gets them seen on social media. Built with React (Vite), GSAP + ScrollTrigger, Lenis smooth scrolling, and four React Bits components.

## Run it

```bash
npm install
npm run dev      # local preview at http://localhost:5173
npm run build    # static site in dist/, ready for GitHub Pages, Netlify or Vercel
```

## Fill these in before launch

All of them are in `src/content.js`:

| Setting | What to put there |
|---|---|
| `BRAND` | Your business name (currently the placeholder "Your Studio"). Also update the `<title>` in `index.html`. |
| `FORM_ENDPOINT` | Where form submissions go, e.g. a Formspree or Basin form URL. Until it is set, the form tells visitors it isn't connected. |
| `CONTACT_EMAIL` | Optional; shows in the footer once set. |

The four shops (Marlow's Garage, Green Acre, Corner Rise, Fade & Co.) and the social posts are **samples**, labelled as such on the page. Swap them for real client work once you have it.

## React Bits licence

The components in `src/reactbits/` come from React Bits (MIT + Commons Clause, see `src/reactbits/LICENSE.md`). You can use them in any website, including client sites you're paid to build. You can't sell or redistribute the components themselves.
