"""Run M5 before and after against the same inputs and exercise T31 callbacks."""
import contextlib
import io
import json
import os
from pathlib import Path
import shutil
import tempfile

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def execute(nb_path, cell_indices, setup=None):
    notebook = json.loads(nb_path.read_text(encoding="utf-8"))
    scope = {}
    for index in cell_indices:
        source = "".join(notebook["cells"][index]["source"])
        if setup:
            source = setup(index, source, scope)
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(source, f"{nb_path.name}:cell{index}", "exec"), scope)
    return scope


def m5(nb_path, target):
    def setup(index, source, scope):
        if index == 1:
            source = source.replace('OUT=ROOT/"outputs/dashboard"', f"OUT=Path({str(target)!r})")
        return source

    return execute(nb_path, [1, 3, 5, 7, 9], setup)


def compare_m5():
    with tempfile.TemporaryDirectory() as folder:
        temporary = Path(folder)
        v1 = m5(HERE / "before/m5_dashboard.ipynb", temporary / "v1")
        v2 = m5(ROOT / "notebooks/m5_dashboard.ipynb", temporary / "v2")
        for key in ("t", "KPI_T", "SH", "CX", "CM", "HHI", "REF"):
            pd.testing.assert_frame_equal(v1[key], v2[key], check_exact=True)
        tables = sorted(v2["T2"].glob("*.csv"))
        assert len(tables) == 7
        for table in tables:
            assert table.read_bytes() == (v1["T2"] / table.name).read_bytes(), table.name
        ax = v2["ax"]
        assert ax["C"].get_xlim() == ax["D"].get_xlim()
        np.testing.assert_array_equal(ax["C"].get_xticks(), ax["D"].get_xticks())
        v2["fig"].canvas.draw()
        renderer = v2["fig"].canvas.get_renderer()
        early = [text for text in ax["A"].texts if text.xy[0] == v2["Y0"]]
        boxes = [text.get_window_extent(renderer) for text in early]
        assert len(boxes) == 2 and not boxes[0].overlaps(boxes[1])
        assert all(box.y0 > ax["A"].bbox.y0 for box in boxes)
        for key, table in (("C", "CX"), ("D", "CM")):
            expected = v2[table].sort_values(v2["Y1"], ascending=False)
            assert [t.get_text() for t in ax[key].get_yticklabels()] == expected.index.tolist()
            flow = "Export" if key == "C" else "Import"
            peers = v2["P"].query("trade_flow == @flow and year == 2024")
            iso = peers.loc[peers.share.idxmax(), "partner_iso3"]
            assert expected.index[0] == v2["NAMES"][iso]
            texts = [t.get_text() for t in ax[key].texts]
            assert texts[:3] == ["○ 2005", "■ 2024", "Δ (pp)"]
            assert texts[3:6] == [v2["format_percent"](expected.iloc[0, i]) for i in range(2)] + [
                v2["format_number"](expected.iloc[0, 2], 1, signed=True)
            ]
        for extension in ("png", "pdf"):
            source = v2["OUT"] / f"dashboard_v2.{extension}"
            shutil.copyfile(source, ROOT / "outputs/dashboard" / source.name)
        print("M5 | V1/V2 chạy đủ 5 cell code; 15/15 tham chiếu mỗi bản.")
        print("M5 | 7 bảng tính bằng nhau chính xác; 7 CSV có cùng bytes.")
        print("M5 | C04A/B cùng thang; thứ tự 2024, tiêu đề cột và số hàng đầu đúng.")
        print("M5 | Hai nhãn C01A năm 2005 nằm trên trục và tách nhau.")
    plt.close("all")


def check_t31():
    notebook = ROOT / "notebooks/story/T31_explorer.ipynb"
    code = json.loads(notebook.read_text(encoding="utf-8"))["cells"]
    indices = [index for index, cell in enumerate(code) if cell["cell_type"] == "code"]
    scope = execute(notebook, indices[:-1])
    previous = bytes(scope["image"].value)
    assert previous.startswith(b"\x89PNG")
    for widget, value in (("chapter_control", "85"), ("flow_control", "Import"),
                          ("year_control", (2019, 2024))):
        scope[widget].value = value
        current = bytes(scope["image"].value)
        assert current.startswith(b"\x89PNG") and current != previous
        previous = current
    annual, _ = scope["render_selection"]("85", 2019, 2024, "Import")
    assert annual["year"].tolist() == list(range(2019, 2025))
    assert annual["status"].eq("ok").all()
    validation = pd.read_csv(ROOT / "outputs/story/animation/t30_validation.csv")
    for flow in ("Export", "Import"):
        _, observed = scope["t30"].calculate_explorer(scope["data"], trade_flow=flow)
        expected = validation.loc[validation.trade_flow.eq(flow)].sort_values("year")
        assert observed["year"].tolist() == expected["year"].tolist() == list(range(2005, 2025))
        np.testing.assert_allclose(observed[["HHI", "CR5"]], expected[["HHI", "CR5"]], rtol=0, atol=1e-8)
    empty = scope["data"].iloc[0:0]
    _, years = scope["t30"].calculate_explorer(empty, start_year=2019, end_year=2020)
    assert scope["build_figure"](empty, years, "all", 2019, 2020, "Export") is None
    print("T31 | Python: 3 callback đổi ảnh; HS85 nhập khẩu 2019–2024 đủ 6 năm.")
    print("T31 | 40 cặp năm–chiều khớp HHI/CR5 với T30; đầu vào rỗng không sinh hình.")


if __name__ == "__main__":
    os.chdir(ROOT)
    compare_m5()
    check_t31()
