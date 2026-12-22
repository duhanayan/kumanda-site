import { assertEquals } from "jsr:@std/assert@1";
import { handle } from "./main.ts";

const get = (u: string) => handle(new Request(u));

Deno.test("pages redirect permanently, keeping path and query", () => {
  for (const [from, to] of [
    ["https://kumanda.site/", "https://leagueremote.com/"],
    ["https://kumanda.site/tr/privacy.html", "https://leagueremote.com/tr/privacy.html"],
    ["https://www.kumanda.site/pair?v=1&hosts=1.2.3.4", "https://leagueremote.com/pair?v=1&hosts=1.2.3.4"],
    ["http://kumanda.site/pair#v=1&key=k", "https://leagueremote.com/pair"],
  ]) {
    const r = get(from);
    assertEquals(r.status, 301, from);
    assertEquals(r.headers.get("location"), to, from);
  }
});

Deno.test("the Universal Link file is served, not redirected", async () => {
  for (const path of ["/.well-known/apple-app-site-association", "/apple-app-site-association"]) {
    const r = get("https://kumanda.site" + path);
    assertEquals(r.status, 200);
    assertEquals(r.headers.get("content-type"), "application/json");
    const body = await r.json();
    assertEquals(body.applinks.details[0].appIDs, ["Q6W9UH774Z.com.duhanayan.kumanda"]);
    assertEquals(body.applinks.details[0].paths.includes("/pair"), true);
  }
});

Deno.test("the App Link file is served when it has statements, never redirected", async () => {
  const links = (await import("./assetlinks.json", { with: { type: "json" } })).default as unknown[];
  const r = get("https://kumanda.site/.well-known/assetlinks.json");
  if (links.length === 0) {
    assertEquals(r.status, 404);
    return;
  }
  assertEquals(r.status, 200);
  assertEquals(r.headers.get("content-type"), "application/json");
  const body = await r.json();
  assertEquals(body[0].target.package_name, "com.duhanayan.leagueremote");
  assertEquals(body[0].relation, ["delegate_permission/common.handle_all_urls"]);
});
