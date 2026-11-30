"""Rebuild the simulated M10 summaries with Python's standard library."""
import csv
from pathlib import Path
from statistics import mean, median

HERE = Path(__file__).resolve().parent
PARTICIPANTS = tuple(f"P{i:02d}" for i in range(1, 6))
CAPS = dict(zip(("T1", "T2", "T3", "T4", "T5", "T6"), (45, 60, 75, 90, 90, 120)))
OUTCOMES = ("pass", "partial", "fail")


def read(name):
    with (HERE / name).open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def write(name, rows):
    with (HERE / name).open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def task_summary(group, name, rows):
    durations = [int(row["elapsed_s"]) for row in rows]
    successes = [int(row["elapsed_s"]) for row in rows if row["outcome"] == "pass"]
    insight = [int(row["insight_score"]) for row in rows if row["insight_score"]]
    counts = {label: sum(row["outcome"] == label for row in rows) for label in OUTCOMES}
    return dict(dataset="simulated", group=group, label=name, attempts=len(rows),
                **counts, pass_rate_pct=round(100 * len(successes) / len(rows), 1),
                median_s=median(durations), mean_s=round(mean(durations), 1),
                median_pass_s=median(successes) if successes else "",
                timeouts=sum(int(row["timed_out"]) for row in rows),
                errors=sum(int(row["error_count"]) for row in rows),
                mean_insight=round(mean(insight), 2) if insight else "")


def main():
    tasks = read("usability_simulated.csv")
    expected = {(person, task) for person in PARTICIPANTS for task in CAPS}
    assert len(tasks) == len(expected) and {(r["participant"], r["task"]) for r in tasks} == expected
    issue_ids = {r["id"] for r in read("improvement_log.csv")}
    for row in tasks:
        seconds, cap = int(row["elapsed_s"]), CAPS[row["task"]]
        assert 0 < seconds <= cap and int(row["timed_out"]) == (seconds == cap)
        assert row["dataset"] == "simulated" and row["outcome"] in OUTCOMES
        assert int(row["error_count"]) >= 0
        assert set(filter(None, row["issue_ids"].split("|"))) <= issue_ids
        if row["task"] == "T6":
            assert int(row["insight_score"]) == 2 - OUTCOMES.index(row["outcome"])
        else:
            assert row["insight_score"] == ""
    results = [task_summary("overall", "all", tasks)]
    for field, labels in (("task", CAPS), ("participant", PARTICIPANTS)):
        results.extend(task_summary(field, label, [row for row in tasks if row[field] == label])
                       for label in labels)
    write("usability_summary.csv", results)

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
    print(f"{len(tasks)} lượt / {len(five)} hồ sơ FST. Đã tạo 2 bảng tổng hợp.")


if __name__ == "__main__":
    main()
