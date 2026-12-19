// ---- routing: canonical host/https, tidy URLs, and old (pre-rebuild WordPress) links sent to the closest new page
const PAGES = Object.keys(FILES).filter(k => k.endsWith("/index.html") && k !== "/index.html").map(k => k.slice(1, -11)).filter(s => s !== "thank-you");
const PLACES = PAGES.filter(s => s.startsWith("roofers-")).map(s => s.slice(8));
const COUNTIES = ["dublin", "meath", "louth", "wicklow", "westmeath", "cavan", "laois", "kildare", "wexford"];
const ASSET_EXT = /\.(css|js|mjs|map|png|jpe?g|webp|gif|svg|ico|avif|xml|txt|json|webmanifest|woff2?|ttf|pdf|zip)$/;
const JUNK = /^\/(wp-admin|wp-login|wp-json|wp-includes|xmlrpc|cgi-bin|\.env|\.git|\.well-known)/;

function longest(list, s) { let b = ""; for (const x of list) if (s.includes(x) && x.length > b.length) b = x; return b; }

function guess(path) {
  const s = path.replace(/[^a-z0-9]+/g, "-");
  const svc = /chimney/.test(s) ? "chimney-repairs" : /flat|grp|fibreglass|fiberglass|felt/.test(s) ? "flat-roofs"
    : /gutter|fascia|facia|soffit|downpipe|down-pipe|bargeboard|barge-board|roofline|upvc/.test(s) ? "fascia-soffit-guttering"
    : /new-roof|re-roof|reroof|slat|tiling|replacement/.test(s) ? "new-roofs"
    : /lead|flashing/.test(s) ? "leadwork-flashing" : /storm|emergency/.test(s) ? "storm-emergency-repairs" : /repair|leak/.test(s) ? "roof-repairs" : "";
  const place = longest(PLACES, s);
  if (place && svc && COUNTIES.includes(place) && FILES["/" + svc + "-" + place + "/index.html"]) return "/" + svc + "-" + place + "/";
  const page = longest(PAGES, s);
  if (page) return "/" + page + "/";
  if (place) return (svc && COUNTIES.includes(place) && FILES["/" + svc + "-" + place + "/index.html"]) ? "/" + svc + "-" + place + "/" : "/roofers-" + place + "/";
  if (svc) return "/" + svc + "/";
  if (/clean|moss/.test(s)) return "/services/";
  if (/contact|quote|enquir/.test(s)) return "/contact/";
  if (/privacy|cookie|gdpr/.test(s)) return "/privacy-policy/";
  if (/gallery|our-work|project|portfolio/.test(s)) return "/our-work/";
  if (/area|location|cover/.test(s)) return "/areas/";
  if (/service/.test(s)) return "/services/";
  if (/about|team|testimonial|review|faq|blog|news/.test(s)) return "/";
  return "";
}

export default {
  async fetch(req) {
    const url = new URL(req.url);
    const dev = url.hostname.endsWith(".workers.dev") || url.hostname === "localhost" || url.hostname === "127.0.0.1";
    const origin = dev ? url.origin : "https://" + url.hostname.replace(/^www\./, "");
    let raw; try { raw = decodeURIComponent(url.pathname); } catch (e) { raw = url.pathname; }
    const go = (path) => Response.redirect(origin + path + url.search, 301);

    let p = raw.replace(/\/{2,}/g, "/");
    // exact file or page
    if (FILES[p] && !p.endsWith("/index.html")) return (p !== raw || origin !== url.origin) ? go(p) : serve(p, url, 200);
    if (p.endsWith("/") && FILES[p + "index.html"]) return (p !== raw || origin !== url.origin) ? go(p) : serve(p + "index.html", url, 200);

    // tidy: lower-case, drop WordPress-style index.php prefix, index files, /amp and /feed endings
    let l = p.toLowerCase().replace(/^\/index\.php(?=\/|$)/, "").replace(/\/index\.(html?|php)$/, "/").replace(/\/(amp|feed)\/?$/, "/");
    if (!l.startsWith("/")) l = "/" + l;
    // old WordPress / Yoast sitemap names -> sitemap index pointing at the real sitemap
    if (/^\/([a-z0-9_-]*sitemap[a-z0-9_-]*)\.xml$/.test(l)) return new Response(
      '<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><sitemap><loc>' + origin + '/sitemap.xml</loc></sitemap></sitemapindex>\n',
      { status: 200, headers: { "content-type": "application/xml", "cache-control": "public, max-age=3600" } });
    if (JUNK.test(l) || l.includes("*") || /^\/wp-[^/]*\.php$/.test(l) || (/^\/wp-content(\/|$)/.test(l) && !ASSET_EXT.test(l))) return serve("/404.html", url, 404);
    if (FILES[l] && !l.endsWith("/index.html")) return go(l);
    const dir = l.endsWith("/") ? l : l + "/";
    if (FILES[dir + "index.html"] && !(ASSET_EXT.test(l))) return go(dir);

    // old theme images -> same photo on the new site
    if (ASSET_EXT.test(l)) {
      const base = l.split("/").pop();
      for (const cand of ["/img/work/" + base, "/img/" + base]) if (FILES[cand]) return go(cand);
      if (/logo/.test(base) && /\.(png|webp|jpe?g|svg)$/.test(base)) return go("/img/logo.png");
      return serve("/404.html", url, 404);
    }
    // any other old page link -> closest matching new page; nothing matches -> real 404 page
    const g = guess(l);
    return g ? go(g) : serve("/404.html", url, 404);
  }
};

function serve(key, url, status) {
  const [body, type] = FILES[key];
  const html = type.startsWith("text/html");
  const cache = status !== 200 ? "no-store"
    : type.startsWith("image/") ? "public, max-age=604800"
    : (!html && url.search) ? "public, max-age=31536000, immutable"
    : "public, max-age=0, must-revalidate";
  return new Response(body, { status, headers: { "content-type": type, "cache-control": cache, "x-content-type-options": "nosniff" } });
}
