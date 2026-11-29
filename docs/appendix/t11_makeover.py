"""Generate the T11 chart makeover from BACI data."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.image as mpimg
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter

from notebooks.house_style.house_style import (
    CONTEXT_COLOR, DIRECT_LABEL, HIGHLIGHT_LINEWIDTH, PARTNER_COLORS, SLIDE_SIZE, SOURCE,
    SUBTITLE, apply_style, format_number, is_partner_code,
)

ROOT = Path(__file__).resolve().parents[2]
SOURCE_CSV = ROOT / "data" / "clean" / "partner_year.csv"
OUT = ROOT / "outputs" / "t11_makeover"
ORIGINAL = OUT / "t11_original_masvn.png"
YEARS = range(2005, 2025)

EU27 = ("AUT BEL BGR HRV CYP CZE DNK EST FIN FRA DEU GRC HUN IRL ITA LVA LTU LUX MLT "
        "NLD POL PRT ROU SVK SVN ESP SWE").split()
ASEAN = "BRN KHM IDN LAO MYS MMR PHL SGP THA".split()
MARKETS = {
    "Hoa Kỳ": ["USA"], "Trung Quốc": ["CHN"], "EU-27": EU27,
    "ASEAN": ASEAN, "Hàn Quốc": ["KOR"], "Nhật Bản": ["JPN"],
}
LABEL_SHIFT = {"Hàn Quốc": 6, "Nhật Bản": -6}  # điểm ảnh, tách hai nhãn sát nhau
HIGHLIGHT = {"Hoa Kỳ": PARTNER_COLORS["USA"], "Trung Quốc": PARTNER_COLORS["CHN"]}
TITLE = "Hoa Kỳ bỏ xa các thị trường xuất khẩu khác của Việt Nam"


def read_exports():
    data = pd.read_csv(SOURCE_CSV, dtype={"partner_code": str, "partner_iso3": str})
    data = data[(data.trade_flow == "Export") & data.year.isin(YEARS)
                & data.partner_iso3.fillna("").map(is_partner_code)]
    table = pd.DataFrame({
        name: data[data.partner_iso3.isin(codes)].groupby("year").trade_usd.sum() / 1e9
        for name, codes in MARKETS.items()
    }).reindex(YEARS)
    if table.isna().any().any():
        raise ValueError("Missing yearly export values for a selected market.")
    return table


def draw_redesign(fig, ax, table):
    for name in reversed(list(MARKETS)):
        series = table[name]
        color = HIGHLIGHT.get(name, CONTEXT_COLOR)
        width = HIGHLIGHT_LINEWIDTH if name in HIGHLIGHT else 1.5
        ax.plot(series.index, series.values, color=color, linewidth=width)
        ax.annotate(f"{name} {format_number(series.iloc[-1], 1)}",
                    (series.index[-1], series.iloc[-1]), xytext=(8, LABEL_SHIFT.get(name, 0)),
                    textcoords="offset points", va="center",
                    color=color if name in HIGHLIGHT else "#555555",
                    fontweight="bold" if name in HIGHLIGHT else "normal",
                    **{k: v for k, v in DIRECT_LABEL.items() if k != "fontweight"})
    ax.set(xlim=(2005, 2024), ylim=(0, 160), xticks=[2005, 2010, 2015, 2020, 2024],
           ylabel="Tỷ USD danh nghĩa")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda value, _: format_number(value)))
    ax.grid(axis="y", alpha=0.25)


def main():
    table = read_exports()
    ratio = table.loc[2024, "Hoa Kỳ"] / table.loc[2024, "Trung Quốc"]
    subtitle = (f"Xuất khẩu hàng hóa theo thị trường, 2005–2024 · năm 2024 Hoa Kỳ "
                f"{format_number(table.loc[2024, 'Hoa Kỳ'], 1)} tỷ USD, gấp "
                f"{format_number(ratio, 1)} lần Trung Quốc")
    source = "Nguồn: CEPII BACI HS2002 V202601, partner_year.csv của P03 · EU-27 theo thành phần hiện nay cho mọi năm"

    with apply_style():
        fig, ax = plt.subplots(figsize=SLIDE_SIZE)
        fig.subplots_adjust(left=0.08, right=0.84, top=0.80, bottom=0.14)
        fig.suptitle(TITLE)
        fig.text(0.5, 0.87, subtitle, **SUBTITLE)
        draw_redesign(fig, ax, table)
        fig.text(0.5, 0.03, source, **SOURCE)
        fig.savefig(OUT / "t11_redesign.png")
        fig.savefig(OUT / "t11_redesign.svg")
        plt.close(fig)

        fig, (left, right) = plt.subplots(1, 2, figsize=(16, 6.75),
                                          gridspec_kw={"width_ratios": [1, 1.15]})
        fig.subplots_adjust(left=0.02, right=0.90, top=0.82, bottom=0.12, wspace=0.12)
        fig.suptitle("T11 · Chart makeover: xuất khẩu của Việt Nam theo thị trường")
        left.imshow(mpimg.imread(ORIGINAL))
        left.set_axis_off()
        left.set_title("Trước: MASVN, Vietnam's exports by market", fontsize=13)
        draw_redesign(fig, right, table)
        right.set_title(f"Sau: {TITLE}", fontsize=13)
        fig.text(0.5, 0.03, "Trước: MASVN Macro Report 10/2024, tr. 11, số liệu tháng 01/2023–09/2024 · "
                 "Sau: " + source.removeprefix("Nguồn: "), **SOURCE)
        fig.savefig(OUT / "t11_before_after.png")
        plt.close(fig)
    return table


if __name__ == "__main__":
    print(main().loc[[2005, 2024]].round(1))
