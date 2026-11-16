---
name: source-quality
description: Which sources and tactics worked for frontier-watch
metadata:
  type: project
---

2026-11-16 findings:
- Same recipe: anthropic.com/news (dated titles, found Fable 5.2) + latent.space/news listing + 3 issue pages (rich numbers). SEC EDGAR 8-K surfaced via search for NVIDIA. Generic OpenAI query returned only July coverage; IPO queries return secondary junk (pasqualepillitteri, tech-insider). Run cost ~$0.45.

2026-11-09 findings:
- Same recipe worked: latent.space/news listing, then 4 issue pages (full bodies with numbers), ThursdAI releases page (thursdai.news/releases/2026-11) gave a dated table. Search verification: named stories (OpenAI kernel, METR, Kimi, Inkling) all corroborated; generic "new models this week" query is tracker junk. Anthropic news page had nothing new. Run cost ~$0.45.

2026-11-02 findings:
- latent.space/news/ listing page then the individual issue URL (e.g. latent.space/p/ainews-gemini-4-carbon/) gave full bodies with AA numbers — fetch the issue, not just the list. Anthropic news page again good. Named-story searches (Mistral weights, S-1, Alphabet) worked; the OpenAI generic query returned junk. pasqualepillitteri.it and braindetox.kr are low quality. Run cost ~$0.55 with 9 searches and 3 fetches.

2026-10-26 findings:
- WebFetch https://www.anthropic.com/news works and lists dated posts (best primary check). openai.com/news returns 403.
- news.smol.ai redirects to https://latent.space/news/ — fetching it gives a dated headline list per day (headlines only, no bodies). Best leading-edge index found; verify each headline with a follow-up search (Kimi 3.1 Pro and 722-math-papers did not verify).
- Search snippets: letsdatascience.com, decrypt, techcrunch, ppc.land useful; orcarouter/af.net/aitoolly/manifold are low quality — cross-check.
- Generic "this week" queries return mostly trackers; named-story queries work much better.
- Budget: a full run cost ~$0.65 with ~14 searches and 5 fetches.
