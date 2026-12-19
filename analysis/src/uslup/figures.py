"""Faz B-5: rapor şekilleri (PNG, `reports/sekiller/`). Hepsi ana LR'den; sayılar `degerlendirme.md` ile aynı kaynaktan.

Renkler dataviz varsayılan paletinin ilk üç kategorik yuvası (beyaz zeminde doğrulanmış): dönem → sabit renk.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

from .evaluate import Dataset, author_vote  # noqa: E402
from .features import SHARED  # noqa: E402

PERIODS = ("Tanzimat", "Servet-i Fünun", "Erken Cumhuriyet")
COLORS = {"Tanzimat": "#257de0", "Servet-i Fünun": "#f47230", "Erken Cumhuriyet": "#00b894"}
TEXT, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
BLUES = LinearSegmentedColormap.from_list("mavi", ["#ffffff", "#9dc8f7", "#257de0", "#0e3d7e"])


def feature_labels() -> dict[str, str]:
    spec = json.loads((SHARED / "features.json").read_text(encoding="utf-8"))
    labels = {f["id"]: f["ad"] for f in spec["özellikler"] if "ad" in f}
    fw = json.loads((SHARED / "lexicons" / "islev_sozcukleri.json").read_text(encoding="utf-8"))
    labels.update({e["id"]: labels["işlev"].format(kelime=e["kelimeler"][0]) for e in fw["sözcükler"]})
    return labels


def _style(ax) -> None:
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(GRID)
    ax.tick_params(colors=MUTED, labelcolor=TEXT)


def _save(fig, path: Path) -> Path:
    fig.tight_layout()
    fig.savefig(path, dpi=200, facecolor="white")
    plt.close(fig)
    return path


def confusion(lr: pd.DataFrame, path: Path) -> Path:
    labels = [p for p in PERIODS if p in set(lr["gercek"])]
    cm = pd.crosstab(lr["gercek"], lr["tahmin"]).reindex(index=labels, columns=labels, fill_value=0).to_numpy()
    share = cm / cm.sum(axis=1, keepdims=True)
    fig, ax = plt.subplots(figsize=(5.6, 4.4))
    ax.imshow(share, cmap=BLUES, vmin=0, vmax=1)
    for i in range(len(labels)):
        for j in range(len(labels)):
            ax.text(j, i, f"{cm[i, j]}\n%{100 * share[i, j]:.0f}", ha="center", va="center", fontsize=10,
                    color="white" if share[i, j] > 0.55 else TEXT)
    ax.set_xticks(range(len(labels)), [x.replace(" ", "\n", 1) for x in labels])
    ax.set_yticks(range(len(labels)), labels)
    ax.set_xlabel("Tahmin edilen dönem", color=MUTED)
    ax.set_ylabel("Gerçek dönem", color=MUTED)
    ax.tick_params(length=0, labelcolor=TEXT)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title("Karışıklık matrisi (LR, pasaj sayısı ve satır yüzdesi)", fontsize=10, color=TEXT, loc="left")
    return _save(fig, path)


def author_accuracy(lr: pd.DataFrame, path: Path) -> Path:
    v = author_vote(lr)
    v["sira"] = v["gercek"].map({p: i for i, p in enumerate(PERIODS)})
    v = v.sort_values(["sira", "pasaj_dogrulugu"], ascending=[False, True])
    fig, ax = plt.subplots(figsize=(6.4, 0.38 * len(v) + 1.2))
    y = np.arange(len(v))
    ax.barh(y, v["pasaj_dogrulugu"], height=0.6, color=[COLORS[p] for p in v["gercek"]], edgecolor="white",
            linewidth=2)
    for yi, (acc, n) in enumerate(zip(v["pasaj_dogrulugu"], v["pasaj"], strict=True)):
        ax.text(acc + 0.01, yi, f"%{100 * acc:.0f} ({n} pasaj)", va="center", fontsize=8, color=TEXT)
    ax.axvline(1 / 3, color=MUTED, linestyle="--", linewidth=1)
    ax.text(1 / 3, len(v) - 0.4, " şans (1/3)", fontsize=8, color=MUTED)
    ax.set_yticks(y, v["yazar"])
    ax.set_xlim(0, 1.15)
    ax.set_xlabel("Doğru tahmin edilen pasaj oranı (yazar eğitimde yokken)", color=MUTED)
    ax.legend(handles=[Patch(color=COLORS[p], label=p) for p in PERIODS], frameon=False, fontsize=8,
              loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=3)
    _style(ax)
    ax.set_title("Yazar başına doğruluk (LR)", fontsize=10, color=TEXT, loc="left")
    return _save(fig, path)


def coefficients(coef: pd.DataFrame, path: Path, n: int = 12) -> Path:
    top = coef.head(n).iloc[::-1]
    names = feature_labels()
    fig, ax = plt.subplots(figsize=(7, 0.42 * n + 1.4))
    y = np.arange(len(top))
    h = 0.26
    for k, p in enumerate(PERIODS):
        ax.barh(y + (1 - k) * h, top[p], height=h, color=COLORS[p], label=p, edgecolor="white", linewidth=1)
    ax.axvline(0, color=MUTED, linewidth=1)
    ax.set_yticks(y, [names.get(i, i) for i in top.index])
    ax.set_xlabel("Standartlaştırılmış katsayı (+: o döneme doğru iter)", color=MUTED)
    ax.legend(frameon=False, fontsize=8, loc="lower right")
    _style(ax)
    ax.set_title(f"En etkili {n} özellik (tüm veride LR; yorum içindir)", fontsize=10, color=TEXT, loc="left")
    return _save(fig, path)


def distributions(ds: Dataset, coef: pd.DataFrame, path: Path, n: int = 5) -> Path:
    """Katsayısı en büyük n özelliğin dönemlere göre dağılımı (köken özellikleri tam sözlükle, `ozellikler.csv`)."""
    names = feature_labels()
    spec = json.loads((SHARED / "features.json").read_text(encoding="utf-8"))
    units = {f["id"]: f.get("birim", "") for f in spec["özellikler"]}
    feats = list(coef.index[:n])
    fig, axes = plt.subplots(1, n, figsize=(2.6 * n, 3.4))
    for ax, f in zip(axes, feats, strict=True):
        data = [ds.df.loc[ds.df["dönem"] == p, f] for p in PERIODS]
        bp = ax.boxplot(data, patch_artist=True, widths=0.6, showfliers=False,
                        medianprops={"color": TEXT, "linewidth": 1.5})
        for patch, p in zip(bp["boxes"], PERIODS, strict=True):
            patch.set(facecolor=COLORS[p], edgecolor="white", alpha=0.9)
        ax.set_xticks([1, 2, 3], ["Tanz.", "S-i F.", "E. Cum."], fontsize=8)
        ax.set_title(names.get(f, f), fontsize=9, color=TEXT)
        ax.set_ylabel(units.get(f, units["işlev"]), fontsize=8, color=MUTED)
        _style(ax)
    fig.suptitle("Dönemlere göre en etkili 5 özellik (değerlendirmedeki pasajlar; aykırı değerler gizli)",
                 fontsize=10, color=TEXT, x=0.01, ha="left")
    return _save(fig, path)


def make_figures(ds: Dataset, pred: pd.DataFrame, coef: pd.DataFrame, out_dir: Path) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    lr = pred[pred["model"] == "lr"]
    return [confusion(lr, out_dir / "sekil1_karisiklik.png"),
            author_accuracy(lr, out_dir / "sekil2_yazar_dogrulugu.png"),
            coefficients(coef, out_dir / "sekil3_katsayilar.png"),
            distributions(ds, coef, out_dir / "sekil4_dagilim.png")]
