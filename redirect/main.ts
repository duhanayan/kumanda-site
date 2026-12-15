// kumanda.site → leagueremote.com. Everything gets a permanent redirect with the same path and query
// (browsers keep the "#..." part of pairing links across it), except the Universal Link file: Apple
// fetches it without following redirects, and app 1.6.0 only trusts kumanda.site, so it is served here.
// Same for Android's App Link file (assetlinks.json, written by build.py; 404 while it is empty).
import aasa from "./aasa.json" with { type: "json" };
import assetlinks from "./assetlinks.json" with { type: "json" };

export const TARGET = "https://leagueremote.com";
const AASA = JSON.stringify(aasa, null, 2) + "\n";
const ASSETLINKS = (assetlinks as unknown[]).length ? JSON.stringify(assetlinks, null, 2) + "\n" : null;

export function handle(request: Request): Response {
  const url = new URL(request.url);
  if (url.pathname === "/.well-known/apple-app-site-association" || url.pathname === "/apple-app-site-association") {
    return new Response(AASA, { headers: { "content-type": "application/json", "cache-control": "max-age=3600" } });
  }
  if (url.pathname === "/.well-known/assetlinks.json") {
    if (!ASSETLINKS) return new Response("not found\n", { status: 404 });
    return new Response(ASSETLINKS, { headers: { "content-type": "application/json", "cache-control": "max-age=3600" } });
  }
  return new Response(null, { status: 301, headers: { location: TARGET + url.pathname + url.search } });
}

export default { fetch: handle };
