import { Link } from "react-router-dom";
import { SiteHead, faqJsonLd, canonical, SITE } from "../../lib/seo";

/**
 * PlaySeo — the public, crawlable marketing block + <head> for /play, the
 * transactional SEO landing ("play dama online", "filipino checkers online",
 * "dama online free"). Rendered additively BELOW the approved Play hub layout
 * (which is untouched) and prerendered to static HTML.
 *
 * ACCURACY (verified against PlayHubPage's own gating logic): Play vs AI and
 * local play need no sign-in; Quick Match and private rooms need a session but
 * allow guest accounts; Ranked requires a free (non-guest) account. The game is
 * free to play. Keep every claim here consistent with that.
 */

export const PLAY_FAQ: { q: string; a: string }[] = [
  {
    q: "Can I play Filipino Dama online for free?",
    a: "Yes. Play in your browser without a download. AI practice needs no sign-in; casual and private online games accept a guest session, while ranked play requires a free account.",
  },
  {
    q: "Can I play dama against the computer?",
    a: "Yes. The Play vs AI mode has Easy, Normal, and Hard difficulties and works without an account — open the site and start playing immediately.",
  },
  {
    q: "Can I play dama online with friends?",
    a: "Yes. Sign in or play as a guest to create a private room and share its invite code. Quick Match offers casual games against other online players.",
  },
  {
    q: "How does ranked dama work?",
    a: "Ranked matches are rated, and a win earns 25 trophies toward the ladder. Ranked requires a free, non-guest account.",
  },
  {
    q: "Can I play Filipino Dama on my phone?",
    a: "Yes. You can open the game in a browser on your phone and choose a play mode from this page.",
  },
  {
    q: "Which Filipino Dama rules does the game use?",
    a: "Captures are mandatory, and you must take a sequence capturing the most pieces. Men can capture backward, and crowned damas move along open diagonals. See the full rules guide for details.",
  },
];

function videoGameJsonLd(): object {
  return {
    "@context": "https://schema.org",
    "@type": "VideoGame",
    name: "Filipino Dama",
    alternateName: ["Dama", "Filipino Checkers", "FilipinoDama Royal"],
    description:
      "Free online Filipino Dama (Filipino checkers) — play vs AI or real players in ranked multiplayer, with authentic mandatory-capture rules and flying damas.",
    genre: "Board game",
    gamePlatform: ["Web browser", "Android"],
    playMode: ["SinglePlayer", "MultiPlayer"],
    applicationCategory: "GameApplication",
    operatingSystem: "Web, Android",
    offers: { "@type": "Offer", price: "0", priceCurrency: "PHP" },
    author: { "@type": "Organization", name: SITE.brand },
    publisher: { "@type": "Organization", name: SITE.name, logo: { "@type": "ImageObject", url: SITE.logo } },
    image: SITE.ogImage,
    url: canonical("/play"),
  };
}

const H2: React.CSSProperties = { font: "800 22px Cinzel,serif", color: "var(--gold-lt)", margin: "0 0 10px" };
const H3: React.CSSProperties = { font: "700 15px Inter", color: "var(--gold-lt)", margin: "18px 0 6px" };
const P: React.CSSProperties = { font: "400 14px/1.75 Inter", color: "var(--ink)", margin: "0 0 12px" };

export function PlaySeo() {
  return (
    <>
      <SiteHead
        title="Play Filipino Dama Online Free | Pinoy Dama"
        description="Play Filipino Dama online free in your browser — no download. Practice vs AI, face real players in ranked matches, or create a private game with friends."
        path="/play"
        jsonLd={[videoGameJsonLd(), faqJsonLd(PLAY_FAQ)]}
      />
      <section className="frame fd-card-m" style={{ maxWidth: 980, margin: "26px auto 0", padding: "34px 34px 40px" }} aria-labelledby="play-seo">
        <article>
          <h2 id="play-seo" style={H2}>
            Play Filipino Dama Online — Free, No Download
          </h2>
          <p style={P}>
            <strong>FilipinoDama Royal</strong> is the home of Filipino Dama online: the authentic
            Philippine checkers game — mandatory captures, maximum-capture rule, flying damas —
            playable free in your browser. Choose AI practice without signing in, or start an
            online game with a guest session. Ranked matches require a free account.
          </p>

          <h3 style={H3}>Four ways to play</h3>
          <p style={P}>
            <strong>Play vs AI</strong> — three difficulty levels, no sign-in needed, perfect for
            learning the forced-capture rhythm. <strong>Quick Match</strong> — casual online games.
            <strong> Ranked</strong> — play rated matches and earn 25 trophies per win.{" "}
            <strong>Private rooms</strong> — create a room and share its code with a friend.
          </p>

          <h3 style={H3}>Authentic rules, fair play</h3>
          <p style={P}>
            The game follows the{" "}
            <Link to="/learn" style={{ color: "var(--gold)" }}>Filipino Dama rules</Link>: captures
            are mandatory, the sequence capturing the most pieces is required, men can capture
            forward and backward, and a crowned dama moves along open diagonals. Ready to win more?{" "}
            <Link to="/strategy" style={{ color: "var(--gold)" }}>Learn dama strategy</Link>.
          </p>
          <p style={P}>
            In an online Dama game, why might a one-piece jump be unavailable? If another legal
            sequence captures two pieces, you must take that longer capture instead. Review the{" "}
            <Link to="/learn#quick-rules" style={{ color: "var(--gold)" }}>quick rules</Link> before your first match.
          </p>

          <h2 style={{ ...H2, marginTop: 28 }}>Playing Online — FAQ</h2>
          {PLAY_FAQ.map((f) => (
            <div key={f.q}>
              <h3 style={H3}>{f.q}</h3>
              <p style={P}>{f.a}</p>
            </div>
          ))}
        </article>
      </section>
    </>
  );
}
