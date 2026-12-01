"""Rebuild the simulated M10 summaries with Python's standard library."""
import csv
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
PARTICIPANTS = tuple(f"P{i:02d}" for i in range(1, 6))


def read(name):
    with (HERE / name).open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def write(name, rows):
    with (HERE / name).open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    issue_ids = {row["id"] for row in read("improvement_log.csv")}
    five = read("five_second_simulated.csv")
    assert len(five) == len(PARTICIPANTS) and {r["participant"] for r in five} == set(PARTICIPANTS)
    fst = []
    for number, field in enumerate(("scope", "message", "magnitude"), 1):
        scores = [int(row[f"{field}_score"]) for row in five]
        assert set(scores) <= {0, 1} and all(row["dataset"] == "simulated" for row in five)
        assert all(set(row["issue_ids"].split("|")) <= issue_ids for row in five)
        fst.append(dict(dataset="simulated", question=f"F{number}", correct=sum(scores),
                        total=len(scores), percent=round(100 * mean(scores), 1)))
    write("five_second_summary.csv", fst)
    print(f"{len(five)} hồ sơ FST. Đã tạo bảng tổng hợp.")


if __name__ == "__main__":
    main()
