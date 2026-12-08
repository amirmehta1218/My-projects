import { useEffect, useRef, useState } from 'react';
import { gsap } from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { useGSAP } from '@gsap/react';
import Lenis from 'lenis';
import 'lenis/dist/lenis.css';

import NeonLogo from './reactbits/NeonLogo.jsx';
import LightRays from './reactbits/LightRays.jsx';
import SplitText from './reactbits/SplitText.jsx';
import { BRAND, CONTACT_EMAIL, NAV, HERO, SHOPS, SEEN, HOW, CLOSE } from './content.js';
import { LeadForm } from './LeadForm.jsx';
import { Icon } from './Icon.jsx';

gsap.registerPlugin(ScrollTrigger, useGSAP);

const prefersReducedMotion = () =>
  typeof window !== 'undefined' && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

const TUBES = {
  pink: { base: '#ff4fa3', colors: ['#ffe3f1', '#ffb0d6', '#ff6fb5', '#ff3d97', '#d11a72', '#7a0c44', '#2a0518'] },
};

function useSmoothScroll() {
  useEffect(() => {
    if (prefersReducedMotion()) return undefined;
    const lenis = new Lenis({ lerp: 0.11, wheelMultiplier: 0.9 });
    lenis.on('scroll', ScrollTrigger.update);
    const tick = (time) => lenis.raf(time * 1000);
    gsap.ticker.add(tick);
    gsap.ticker.lagSmoothing(0);

    const onClick = (event) => {
      const link = event.target.closest('a[href^="#"]');
      if (!link) return;
      const target = document.querySelector(link.getAttribute('href'));
      if (!target) return;
      event.preventDefault();
      lenis.scrollTo(target, { offset: -64, duration: 1.3 });
      history.replaceState(null, '', link.getAttribute('href'));
    };
    document.addEventListener('click', onClick);
    return () => {
      document.removeEventListener('click', onClick);
      gsap.ticker.remove(tick);
      lenis.destroy();
    };
  }, []);
}

function canUseWebGL2() {
  try {
    return !!document.createElement('canvas').getContext('webgl2');
  } catch {
    return false;
  }
}

function Header() {
  return (
    <header className="topbar">
      <a className="plaque plaque--brand" href="#top">
        {BRAND}
      </a>
      <nav aria-label="Main">
        <ul className="topbar__nav">
          {NAV.map((item) => (
            <li key={item.href}>
              <a href={item.href}>{item.label}</a>
            </li>
          ))}
        </ul>
      </nav>
      <a className="door-plaque door-plaque--small" href="#open">
        Light it up
      </a>
    </header>
  );
}

function StreetLamp() {
  return (
    <svg className="lamp" viewBox="0 0 220 120" aria-hidden="true">
      <path d="M0 18 H150 Q172 18 176 40" fill="none" stroke="#1d2033" strokeWidth="9" strokeLinecap="round" />
      <path d="M150 34 h52 l-8 18 h-36 z" fill="#1d2033" />
      <ellipse cx="176" cy="54" rx="20" ry="5" fill="#ffd38a" />
    </svg>
  );
}

function HeroSign({ name }) {
  const [gl] = useState(canUseWebGL2);
  const lit = name.trim().length > 0;
  const text = (lit ? name.trim() : HERO.signDefault).slice(0, 28);
  return (
    <div className={`sign-board${lit ? ' is-lit' : ''}`}>
      <span className="sr-only" aria-live="polite">
        {lit ? `Sign reads ${text}` : ''}
      </span>
      {gl ? (
        <NeonLogo
          text={text}
          fontFamily="'Tilt Neon'"
          fontWeight={400}
          scale={0.86}
          baseColor={TUBES.pink.base}
          colors={TUBES.pink.colors}
          heat={0.55}
          idle="drift"
          speed={1.2}
          interactive={false}
          igniteOnClick={false}
          opacity={lit ? 1 : 0.22}
          aria-hidden="true"
        />
      ) : (
        <span className="neon-text neon-text--pink" aria-hidden="true">
          {text}
        </span>
      )}
    </div>
  );
}

function Hero({ name, setName }) {
  const reduced = prefersReducedMotion();
  return (
    <section className="hero" id="top" aria-labelledby="hero-title">
      <div className="hero__rays" aria-hidden="true">
        <LightRays
          raysOrigin="top-left"
          raysColor="#ffc46b"
          raysSpeed={0.5}
          lightSpread={0.55}
          rayLength={1.6}
          tilt={18}
          glow={0.5}
          haze={0.3}
          intensity={0.75}
          followMouse={false}
          cursorShadow={false}
          clickPulse={false}
          noiseAmount={0.05}
        />
      </div>
      <StreetLamp />
      <div className="hero__grid">
        <div className="hero__copy">
          <h1 id="hero-title" className="display">
            {HERO.title.map((line, i) =>
              reduced ? (
                <span className="display__line" key={line}>
                  {line}
                </span>
              ) : (
                <span className="display__line" key={line}>
                  <SplitText
                    text={line}
                    tag="span"
                    splitType="words"
                    effect="rise"
                    mask
                    trigger="load"
                    delay={70 + i * 20}
                    duration={1.1}
                    textAlign="left"
                  />
                </span>
              ),
            )}
          </h1>
          <p className="lede">{HERO.body}</p>
        </div>

        <div className="shop shop--hero">
          <HeroSign name={name} />
          <div className="awning awning--pink" aria-hidden="true" />
          <div className="shop__front">
            <div className="shop__window shop__window--form">
              <LeadForm id="hero-form" name={name} setName={setName} headingLevel={2} />
            </div>
            <div className="shop__door" aria-hidden="true">
              <span className="shop__door-handle" />
            </div>
          </div>
        </div>
      </div>
      <div className="pavement" aria-hidden="true" />
    </section>
  );
}

function MiniSite({ shop }) {
  return (
    <div className={`minisite minisite--${shop.tube}`} aria-hidden="true">
      <div className="minisite__bar">
        <span className="minisite__brand">{shop.name}</span>
        <span className="minisite__menu" />
      </div>
      <p className="minisite__line">{shop.site.line}</p>
      <span className="minisite__action">{shop.site.action}</span>
      <div className="minisite__photo" />
    </div>
  );
}

function StreetShop({ shop }) {
  return (
    <article className={`street-shop street-shop--${shop.tube}`} aria-labelledby={`shop-${shop.id}`}>
      <div className="street-shop__facade">
        <div className="street-shop__sign">
          <span className={`neon-text neon-text--${shop.tube}`} id={`shop-${shop.id}`}>
            {shop.name}
          </span>
        </div>
        <div className={`awning awning--${shop.tube}`} aria-hidden="true" />
        <div className="street-shop__window">
          <MiniSite shop={shop} />
          <span className="sample-sticker">Sample shop</span>
        </div>
      </div>
      <p className="street-shop__trade">{shop.trade}</p>
      <p className="street-shop__note">{shop.note}</p>
    </article>
  );
}

function Street() {
  const sectionRef = useRef(null);
  const trackRef = useRef(null);

  useGSAP(
    () => {
      const shops = gsap.utils.toArray('.street-shop');
      const mm = gsap.matchMedia();
      mm.add(
        { wide: '(min-width: 960px)', motion: '(prefers-reduced-motion: no-preference)' },
        ({ conditions }) => {
          if (!conditions.motion) {
            shops.forEach((s) => s.classList.add('is-lit'));
            return undefined;
          }
          const ignite = (s) => s.classList.add('is-lit');
          const douse = (s) => s.classList.remove('is-lit');
          if (conditions.wide) {
            const track = trackRef.current;
            const distance = () => Math.max(0, track.scrollWidth - window.innerWidth);
            const walk = gsap.to(track, {
              x: () => -distance(),
              ease: 'none',
              scrollTrigger: {
                trigger: sectionRef.current,
                pin: true,
                scrub: 0.8,
                end: () => `+=${distance()}`,
                invalidateOnRefresh: true,
              },
            });
            shops.forEach((s) =>
              ScrollTrigger.create({
                trigger: s,
                containerAnimation: walk,
                start: 'left 70%',
                onEnter: () => ignite(s),
                onLeaveBack: () => douse(s),
              }),
            );
          } else {
            shops.forEach((s) =>
              ScrollTrigger.create({
                trigger: s,
                start: 'top 70%',
                onEnter: () => ignite(s),
                onLeaveBack: () => douse(s),
              }),
            );
          }
          return undefined;
        },
      );
    },
    { scope: sectionRef },
  );

  return (
    <section className="street" id="street" ref={sectionRef} aria-labelledby="street-title">
      <div className="street__track" ref={trackRef}>
        <div className="street__intro">
          <h2 id="street-title" className="heading">
            A dark shop gets walked past.
          </h2>
          <p className="body-copy">
            Most people look a business up before they ever walk in. With no website, there’s nothing to find. Here’s what
            the same street looks like once the lights are on.
          </p>
          <p className="aside-note">The shops below are samples of the kind of sites we build.</p>
        </div>
        {SHOPS.map((shop) => (
          <StreetShop key={shop.id} shop={shop} />
        ))}
      </div>
      <div className="pavement pavement--street" aria-hidden="true" />
    </section>
  );
}

const WINDOW_COUNT = 24;

function Seen() {
  const ref = useRef(null);
  useGSAP(
    () => {
      const windows = gsap.utils.toArray('.facade__window');
      const posts = gsap.utils.toArray('.post');
      const mm = gsap.matchMedia();
      mm.add('(prefers-reduced-motion: no-preference)', () => {
        gsap.fromTo(
          windows,
          { '--lit': 0 },
          {
            '--lit': 1,
            ease: 'none',
            stagger: { each: 0.08, from: 'random' },
            scrollTrigger: { trigger: '.facade', start: 'top 80%', end: 'bottom 45%', scrub: 0.6 },
          },
        );
        gsap.from(posts, {
          y: 28,
          opacity: 0.35,
          duration: 0.9,
          ease: 'expo.out',
          stagger: 0.14,
          scrollTrigger: { trigger: '.phone', start: 'top 75%' },
        });
      });
      mm.add('(prefers-reduced-motion: reduce)', () => {
        gsap.set(windows, { '--lit': 1 });
      });
    },
    { scope: ref },
  );

  return (
    <section className="seen" id="seen" ref={ref} aria-labelledby="seen-title">
      <div className="seen__copy">
        <h2 id="seen-title" className="heading">
          {SEEN.title}
        </h2>
        <p className="body-copy">{SEEN.body}</p>
      </div>
      <div className="seen__scene">
        <div className="facade" aria-hidden="true">
          {Array.from({ length: WINDOW_COUNT }, (_, i) => (
            <span className={`facade__window${i % 5 === 2 ? ' facade__window--phone' : ''}`} key={i} />
          ))}
        </div>
        <figure className="phone">
          <div className="phone__screen">
            <ul className="feed">
              {SEEN.posts.map((post) => (
                <li className="post" key={post.text}>
                  <span className="post__avatar" aria-hidden="true">
                    {post.from.slice(0, 1).toUpperCase()}
                  </span>
                  <div className="post__body">
                    <span className="post__from">@{post.from}</span>
                    <p className="post__text">{post.text}</p>
                    <span className="post__react">
                      <Icon name={post.reacts === 'Saved' ? 'bookmark' : post.reacts === 'Shared' ? 'share' : 'link'} />
                      {post.reacts}
                    </span>
                  </div>
                </li>
              ))}
            </ul>
          </div>
          <figcaption className="aside-note">Sample posts for a sample shop.</figcaption>
        </figure>
      </div>
    </section>
  );
}

function How() {
  return (
    <section className="how" id="how" aria-labelledby="how-title">
      <div className="door">
        <div className="door__glass">
          <div className="placard">
            <h2 id="how-title" className="placard__title">
              {HOW.title}
            </h2>
            <ol className="placard__list">
              {HOW.steps.map((step) => (
                <li key={step.title}>
                  <h3>{step.title}</h3>
                  <p>{step.body}</p>
                </li>
              ))}
            </ol>
          </div>
        </div>
        <span className="door__handle" aria-hidden="true" />
      </div>
    </section>
  );
}

function Close({ name, setName }) {
  const ref = useRef(null);
  useGSAP(
    () => {
      const sign = ref.current.querySelector('.open-sign');
      if (prefersReducedMotion()) {
        sign.classList.add('is-lit');
        return;
      }
      ScrollTrigger.create({
        trigger: sign,
        start: 'top 75%',
        onEnter: () => sign.classList.add('is-lit'),
        onLeaveBack: () => sign.classList.remove('is-lit'),
      });
    },
    { scope: ref },
  );

  return (
    <section className="close" id="open" ref={ref} aria-labelledby="close-title">
      <div className="open-sign" aria-hidden="true">
        <span className="open-sign__word">Open</span>
      </div>
      <div className="close__grid">
        <div>
          <h2 id="close-title" className="heading heading--big">
            {CLOSE.title}
          </h2>
          <p className="body-copy">{CLOSE.body}</p>
        </div>
        <div className="shop__window shop__window--form shop__window--solo">
          <LeadForm id="close-form" name={name} setName={setName} headingLevel={3} />
        </div>
      </div>
    </section>
  );
}

function Footer() {
  return (
    <footer className="footer">
      <span className="plaque plaque--brand">{BRAND}</span>
      <p>Websites built with AI, and the social media to get them seen.</p>
      {CONTACT_EMAIL ? (
        <a href={`mailto:${CONTACT_EMAIL}`}>{CONTACT_EMAIL}</a>
      ) : null}
      <p className="footer__small">© {new Date().getFullYear()} {BRAND}</p>
    </footer>
  );
}

export default function App() {
  const [name, setName] = useState('');
  useSmoothScroll();

  useEffect(() => {
    document.fonts?.ready.then(() => ScrollTrigger.refresh());
  }, []);

  return (
    <>
      <a className="skip-link" href="#hero-form">
        Skip to the form
      </a>
      <Header />
      <main>
        <Hero name={name} setName={setName} />
        <Street />
        <Seen />
        <How />
        <Close name={name} setName={setName} />
      </main>
      <Footer />
    </>
  );
}
