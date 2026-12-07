import sys
p = sys.argv[1]
L = open(p).read().split('\n')
rows = [
"| Indicator | 2026-11-09 | 2026-11-16 | 2026-11-23/30 | 2026-12-07 | Direction | Source |",
"|-----------|-----------|-----------|-----------|-----------|-----------|--------|",
"| Global AI VC funding (Q) | unchanged | unchanged (Q4 data due Jan) | unchanged | unchanged | ⇑ | Crunchbase / PitchBook |",
"| Hyperscaler AI capex | unchanged (Q3 ~$227B; 2026 guide $803-828B) | CoreWeave Q3 capex $14.5B (secondary) | Nvidia Q3 FY27 rev $115.8B, Q4 guide $130B | 2026 big-five est. ~$700-800B; capex > cash flow after buybacks (secondary) | ⇑ | Company filings / secondary |",
"| Enterprise AI adoption % | BTOS ~19.8% vs. exec surveys 70-88% | unchanged | unchanged | unchanged (recycled '~90% no impact' claim = Tier 4) | ↕ | Census BTOS / McKinsey |",
"| AI job postings / exposure | unchanged | unchanged | unchanged | unchanged | ⇑ | Indeed / BLS |",
"| AI-cited layoffs | Challenger Oct: AI 1,265; YTD 121,401 (~20%) | unchanged | unchanged | **Goldman: ~208K AI-attributed cuts May 2023-Oct 2026 (136K in June); Challenger Nov not found** | ↑ (cumulative) | Goldman via Fortune |",
"| BLS productivity (nonfarm) | Q3 prelim +3.6% ann., +2.1% y/y; labor share 53.0% | unchanged | unchanged | unchanged (revision due 12-08) | ⇑ (one prelim quarter) | BLS |",
"| Nonfarm payrolls | Oct +165K, UR 4.1% | unchanged | unchanged | **Nov -6K (cons ~+90K); Sep/Oct revised -78K; UR 4.0% (labor-force exits)** | ↓ | BLS via press |",
"| CPI | n/a | Oct +0.4% m/m, core +0.3%; no y/y | unchanged | unchanged (Nov CPI not yet checked) | ↑ | BLS |",
"| AI startup valuations | IPO talk $1.2-2T | IPO talk $1.5-2T; no price range | unchanged | still no price range found; last private $965B | ⇑ (unconfirmed) | Press |",
"| Anthropic financials | S-1/A: Q3 rev ~$17.0B, op. loss ~$567M | Compute spend Q3 $18.81B (secondary) | unchanged | unchanged | ↗ | SEC filing via secondaries |",
"| AI infra equity valuations | 11-05: Nvidia ~-9%, Nasdaq ~-5.5% | 11-12: CEO exit; Nebius/CoreWeave down (unverified) | Nvidia print (+103% y/y) | not checked this cycle | ↓ | Press |",
"| US GDP / AI contribution | unchanged | unchanged (2nd estimate pending) | unchanged | Zandi (Tier 2/3): AI ~1pt of ~2.5% growth (secondary) | ⇑ | BEA / Moody's |",
"| Fed policy rate | unchanged | unchanged | unchanged | unchanged (FOMC 12-09; Nov payroll miss raises stakes) | → | FOMC |",
"| Central-bank AI systemic-risk chorus | No new entrant | No new entrant | No new entrant | No new entrant | ↕ | Fed / BoE / ECB / BIS / IMF |",
"| Firm-level productivity (academic) | unchanged | unchanged | unchanged | unchanged (no new Tier 1 paper; Sargent: job-loss evidence 'surprisingly weak') | ↗ | NBER |",
"| Nvidia governance | n/a | CEO Huang resigned 11-12; interim CEO Kress | unchanged | unchanged | ↗ | SEC 8-K |",
]
assert L[149].startswith('| Indicator') and L[166].startswith('| Nvidia gov')
L[149:167] = rows
s = '\n'.join(L)
s = s.replace("*Tracker note (2026-11-16): columns shifted; now 10-26 / 11-02 / 11-09 / 11-16.", "*Tracker note (2026-12-07): columns shifted; now 11-09 / 11-16 / 11-23-30 / 12-07.")
entry = "- **[2026-12-07]** — Tracker columns shifted. New: BLS Nov payrolls -6K (UR 4.0%, Sep/Oct revised -78K; via press); Goldman AI Adoption Tracker ~208K AI-attributed layoffs vs ~319K data-center construction jobs (Fortune headline; 319K unverified); Sargent/Zandi/FT-survey commentary; UK AI Economics Institute prospectus. Snippet-only cycle. No debate shift (magnitude: genuinely uncertain; displacement: slow, AI footprint currently shows as infrastructure hiring). Pending: 12-08 productivity revision, 12-09 FOMC, Challenger Nov, Anthropic price range.\n\n"
s = s.replace("## Changelog\n\n", "## Changelog\n\n" + entry, 1)
open(p, 'w').write(s)
