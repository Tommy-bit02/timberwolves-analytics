"""
=============================================================================
Minnesota Timberwolves — 2025-26 Season Analytics
Updated Roster · Naz Reid Trade Analysis · Playoff Odds
=============================================================================
"""
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.ticker as mticker
from matplotlib.gridspec import GridSpec
import warnings
warnings.filterwarnings("ignore")

C = {
    "bg": "#0C1624", "panel": "#111E30", "border": "#1E3050",
    "text": "#E8EDF2", "sub": "#7A94B0",
    "green": "#78BE20", "blue": "#236192", "silver": "#9EA2A2",
    "gold": "#F5C518", "red": "#C8102E", "teal": "#06B6D4",
}

print("=" * 65)
print("  MINNESOTA TIMBERWOLVES 2025-26 ANALYTICS")
print("  Naz Reid Trade · New Roster Chemistry · Playoff Odds")
print("=" * 65)

roster  = pd.read_csv("data/roster_2025_26.csv")
trade   = pd.read_csv("data/naz_reid_trade.csv")
proj    = pd.read_csv("data/season_projections.csv")

# ── Print roster summary ──────────────────────────────────────────────────────
print(f"\n  2025-26 ROSTER — Total Payroll: ${roster['salary_M'].sum():.1f}M\n")
print(f"  {'Player':<25} {'Pos':>4} {'Age':>4} {'PTS':>6} {'REB':>6} {'AST':>6} {'Impact':>8}")
print("  " + "-" * 64)
for _, r in roster.sort_values('ImpactScore', ascending=False).iterrows():
    status_icon = "⭐" if r['status']=='Core' else "🆕" if r['status']=='New' else "📈"
    print(f"  {status_icon} {r['player']:<23} {r['position']:>4} {r['age']:>4} "
          f"{r['PTS']:>6.1f} {r['REB']:>6.1f} {r['AST']:>6.1f} {r['ImpactScore']:>8.2f}")

print(f"\n  NAZ REID TRADE — TOTAL ASSETS OUT:")
total_out = trade['est_value_M'].sum()
print(f"  Estimated total value sent to Golden State: ~${total_out}M")
for _, r in trade.iterrows():
    print(f"  → {r['asset']:<35} ~${r['est_value_M']}M")

print(f"\n  SEASON PROJECTIONS:")
for _, r in proj.iterrows():
    print(f"  {r['scenario']:<14} {r['wins']}W-{r['losses']}L  "
          f"Seed {r['playoff_seed']}  Playoffs: {'✅' if r['makes_playoffs'] else '❌'}")
    print(f"               {r['notes']}")

# ── Save processed outputs ────────────────────────────────────────────────────
roster.to_csv("outputs/roster_analysis.csv", index=False)
proj.to_csv("outputs/projections.csv", index=False)

# ── Visualization ─────────────────────────────────────────────────────────────
fig = plt.figure(figsize=(18, 11), facecolor=C["bg"])
fig.suptitle("Minnesota Timberwolves 2025-26 — Updated Roster Analytics",
             fontsize=21, fontweight="bold", color=C["text"], y=0.97)
fig.text(0.5, 0.935,
         "Naz Reid trade impact · New chemistry · Ant-Man's expanded role · Playoff odds",
         ha='center', fontsize=11, color=C["sub"])

gs = GridSpec(2, 3, figure=fig, hspace=0.44, wspace=0.35,
              left=0.06, right=0.97, top=0.90, bottom=0.07)

# A: Impact scores
ax1 = fig.add_subplot(gs[0, :2])
ax1.set_facecolor(C["panel"])
for sp in ax1.spines.values(): sp.set_edgecolor(C["border"])

r_sorted = roster.sort_values('ImpactScore', ascending=True)
bar_cols  = [C["gold"] if p=='Anthony Edwards' else
             C["teal"] if s=='New' else C["blue"]
             for p,s in zip(r_sorted['player'], r_sorted['status'])]
hb = ax1.barh(r_sorted['player'], r_sorted['ImpactScore'],
              color=bar_cols, edgecolor=C["bg"], height=0.6)
for bar, row in zip(hb, r_sorted.itertuples()):
    ax1.text(bar.get_width()+0.1, bar.get_y()+bar.get_height()/2,
             f"{row.ImpactScore:.2f}  ({row.PTS}pts/{row.REB}reb/{row.AST}ast)",
             va='center', fontsize=8.5, color=C["text"])
ax1.set_title("2025-26 Player Impact Scores — Updated Roster",
              fontsize=13, fontweight='bold', color=C["text"], pad=8)
ax1.set_xlabel("Composite Impact Score", color=C["sub"])
ax1.tick_params(axis='y', labelsize=9.5, colors=C["text"])
ax1.set_xlim(0, r_sorted['ImpactScore'].max()*1.45)
gold_p = mpatches.Patch(color=C["gold"],  label='Anthony Edwards (Franchise Star)')
new_p  = mpatches.Patch(color=C["teal"],  label='New Additions')
core_p = mpatches.Patch(color=C["blue"],  label='Returning Core')
ax1.legend(handles=[gold_p,new_p,core_p], fontsize=9, framealpha=0.2,
           labelcolor=C["text"], facecolor=C["panel"], edgecolor=C["border"])

# B: Trade asset values
ax2 = fig.add_subplot(gs[0, 2])
ax2.set_facecolor(C["panel"])
for sp in ax2.spines.values(): sp.set_edgecolor(C["border"])
t_player = trade[trade['type']=='Player']
t_picks  = trade[trade['type']=='Draft Pick']
ax2.pie([t_player['est_value_M'].sum(), t_picks['est_value_M'].sum()],
        colors=[C["red"], C["gold"]], startangle=90,
        wedgeprops=dict(width=0.5, edgecolor=C["bg"], linewidth=2))
ax2.text(0, 0.1, f"~${trade['est_value_M'].sum()}M", ha='center',
         fontsize=16, fontweight='bold', color=C["text"])
ax2.text(0, -0.15, "total sent\nto GSW", ha='center', fontsize=9, color=C["sub"])
ax2.set_title("Naz Reid Trade\nAsset Value Breakdown",
              fontsize=11, fontweight='bold', color=C["text"], pad=8)
pl_p = mpatches.Patch(color=C["red"],  label=f"Naz Reid (~$35M)")
pk_p = mpatches.Patch(color=C["gold"], label=f"Draft Picks (~$55M)")
ax2.legend(handles=[pl_p,pk_p], fontsize=8.5, framealpha=0.2,
           labelcolor=C["text"], facecolor=C["panel"], edgecolor=C["border"],
           loc='lower center')

# C: Season projections
ax3 = fig.add_subplot(gs[1, :2])
ax3.set_facecolor(C["panel"])
for sp in ax3.spines.values(): sp.set_edgecolor(C["border"])

scenarios = proj['scenario'].tolist()
wins      = proj['wins'].tolist()
net_rtgs  = proj['net_rating_proj'].tolist()
x3        = np.arange(len(scenarios))
w3        = 0.35
scen_cols = [C["green"], C["blue"], C["red"]]
b1 = ax3.bar(x3-w3/2, wins, w3, color=scen_cols,
             edgecolor=C["bg"], alpha=0.9, label='Projected Wins')
ax3.axhline(41, color=C["silver"], linewidth=1.2, linestyle='--', alpha=0.6)
ax3.text(2.4, 42, '.500 line', fontsize=8, color=C["silver"])
for bar, w, nr in zip(b1, wins, net_rtgs):
    ax3.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.5,
             f"{w}W\nNR: {nr:+.1f}", ha='center', fontsize=9,
             color=C["text"], fontweight='bold')
ax3.set_xticks(x3)
ax3.set_xticklabels(scenarios, fontsize=11, color=C["text"])
ax3.set_ylabel("Projected Wins", color=C["sub"])
ax3.set_ylim(0, 65)
ax3.set_title("2025-26 Season Projections — Three Scenarios\n"
              "Chemistry timeline is the critical variable",
              fontsize=12, fontweight='bold', color=C["text"], pad=8)

# D: Chemistry & playoff odds
ax4 = fig.add_subplot(gs[1, 2])
ax4.set_facecolor(C["panel"])
for sp in ax4.spines.values(): sp.set_edgecolor(C["border"])
ax4.set_xticks([]); ax4.set_yticks([])
ax4.set_title("Key Storylines\n2025-26 Season", fontsize=11,
              fontweight='bold', color=C["text"], pad=8)
storylines = [
    ("🐺 Ant-Man Ascends",   "Top-5 MVP candidate\n~30 PPG projection"),
    ("🆕 New Pieces",         "DiVincenzo + Shannon Jr.\nbring shooting depth"),
    ("🏀 Randle Fit",         "PF/C versatility key\nwith Gobert at center"),
    ("📊 Pick Cost",          "2033 unprotected 1st\nhigh long-term risk"),
    ("🔑 Conley Health",      "At 34, availability\ndetermines ceiling"),
]
for i, (title, detail) in enumerate(storylines):
    y = 0.88 - i*0.175
    ax4.text(0.05, y, title, transform=ax4.transAxes,
             fontsize=9, color=C["gold"], fontweight='bold')
    ax4.text(0.08, y-0.07, detail, transform=ax4.transAxes,
             fontsize=7.5, color=C["sub"])

fig.text(0.5, 0.005,
         "⚠️  Portfolio & educational use · Stats from Basketball Reference / ESPN · 2026",
         ha='center', fontsize=7, color=C["sub"], style='italic')

path = "outputs/chart1_wolves_2026.png"
fig.savefig(path, dpi=150, bbox_inches='tight', facecolor=C["bg"])
plt.close(fig)
print(f"\n  ✅ Chart saved → {path}")
print("\n✅ Timberwolves 2026 update complete.\n")
