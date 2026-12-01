import sys
p = sys.argv[1]
L = open(p).read().split('\n')
start = 145
end = 163
new = '''*Tracker note (2026-11-16): columns shifted; now 10-26 / 11-02 / 11-09 / 11-16. Older readings are in prior reports and the changelog. "Unchanged" = no fresher data located, not confirmed static.*

| Indicator | 2026-10-26 | 2026-11-02 | 2026-11-09 | 2026-11-16 | Direction | Source |
|-----------|-----------|-----------|-----------|-----------|-----------|--------|
| Global AI VC funding (Q) | unchanged (Crunchbase Q3 $159B, AI 64%) | unchanged | unchanged | unchanged (Q4 data due Jan) | ⇑ | Crunchbase / PitchBook |
| Hyperscaler AI capex | TSMC 2026 capex $60-64B; ASML supply short through 2028 | Q3 ~$227B (+20% QoQ); 2026 guide $803-828B | unchanged | CoreWeave Q3 capex $14.5B, Nebius 2027 capex $40-45B (secondary, unverified); Nvidia Q3 due 11-17 | ⇑ | Company filings / secondary |
| Enterprise AI adoption % | unchanged | unchanged | unchanged (BTOS ~19.8% vs. exec surveys 70-88%) | unchanged | ↕ | Census BTOS / McKinsey |
| AI job postings / exposure | unchanged | unchanged | unchanged | unchanged | ⇑ | Indeed / BLS |
| AI-cited layoffs (Challenger) | unchanged | unchanged | Oct: AI 1,265; YTD 121,401 of 617,189 (~20%); inconsistent, secondary | unchanged (Nov due early Dec; primary PDF still not fetched) | ↓ (cooling) | Challenger via HCAmag |
| BLS productivity (nonfarm) | unchanged | unchanged | Q3 prelim +3.6% ann., +2.1% y/y; labor share 53.0% | unchanged (revision 12-08) | ⇑ (one prelim quarter) | BLS |
| Nonfarm payrolls | unchanged | unchanged | Oct +165K, UR 4.1% | unchanged (Nov report due early Dec) | ↑ (noisy) | BLS |
| CPI (NEW) | Sept 3.7% y/y headline, core 2.6% (secondary) | n/a | n/a | **Oct +0.4% m/m, core +0.3%; electricity +0.9%; no y/y (Oct 2025 not collected)** | ↑ | BLS |
| AI startup valuations | unchanged | Anthropic $965B (last round) | IPO talk $1.2-2T (conflicting) | IPO talk $1.5-2T, institutions $1.5-1.6T; no price range | ⇑ (unconfirmed) | Press |
| Anthropic financials | n/a | n/a | S-1/A: Q3 rev ~$17.0B, op. loss ~$567M, commitments ~$895B | Compute spend Q3 $18.81B vs $4.38B (secondary) | ↗ | SEC filing via secondaries |
| AI infra equity valuations | CoreWeave bonds >15%; Nasdaq >3% off high | unchanged | 11-05: Nvidia ~-9%, Nasdaq ~-5.5% | 11-12: Nvidia CEO exit; Nebius ~-17%, CoreWeave ~-7% (unverified) | ↓ | Press |
| US GDP / AI contribution | ING: AI capex 36-50% of growth | Q3 +3.4% adv.; AI equip+software ~0.9-1.1pp | unchanged | unchanged (2nd estimate pending) | ⇑ | BEA |
| Fed policy rate | Hike in Sept; Warsh 10-16 | 3.75-4.00% hold | unchanged | unchanged (FOMC 12-09) | → | FOMC |
| Central-bank AI systemic-risk chorus | IMF joined; Warsh "shock" | No new entrant | No new entrant | No new entrant (Fed survey "87%" claim unverified) | ↕ | Fed / BoE / ECB / BIS / IMF |
| Firm-level productivity (academic) | unchanged | unchanged | unchanged | unchanged (no new Tier 1 paper found) | ↗ | NBER |
| Nvidia governance (NEW) | n/a | n/a | n/a | CEO Huang resigned 11-12 (8-K); interim CEO Kress | ↗ | SEC 8-K |'''.split('\n')
assert L[start].startswith('*Tracker note'), L[start][:40]
assert L[end - 1].startswith('| Firm-level'), L[end - 1][:40]
L[start:end] = new
t = '\n'.join(L)
t = t.replace('date: 2026-11-09', 'date: 2026-11-16', 1)
open(p, 'w').write(t)
