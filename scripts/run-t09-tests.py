#!/usr/bin/env python3
"""Run T09 assertions and decision-engine smoke; Python standard library only."""
import argparse
import csv
import os
from pathlib import Path
import shutil
import subprocess
import sys


def read_results(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.reader(stream))
    for index, row in enumerate(rows):
        if "[run number]" in row and "[step]" in row:
            header = row
            records = []
            for values in rows[index + 1:]:
                if not values or not any(values):
                    continue
                if len(values) != len(header):
                    raise ValueError(f"Malformed CSV row in {path.name}: {values}")
                records.append(dict(zip(header, values)))
            if not records:
                raise ValueError(f"No result records in {path.name}")
            return records
    raise ValueError(f"No BehaviorSpace header in {path.name}")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", choices=["docker", "native"], default="docker")
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--suite", type=Path)
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--netlogo-home", type=Path, help="Required for native engine")
    args = parser.parse_args()
    print(f"Preparing T09 tests ({args.engine})...", flush=True)
    root = args.repo_root.resolve()
    suite = (args.suite or root / "tests/t09/experiments.xml").resolve()
    output = (args.output_dir or root / "experiments/results/t09").resolve()
    model = root / "model/WarehouseRobot.nlogox"
    original_experiments = root / "experiments/experiments.xml"
    for path in [model, suite, original_experiments]:
        require(path.is_file(), f"Missing file: {path}")
    output.mkdir(parents=True, exist_ok=True)

    def docker_path(path):
        try:
            relative = path.resolve().relative_to(root)
        except ValueError as error:
            raise ValueError("Docker paths must be inside --repo-root") from error
        return "/workspace/" + relative.as_posix()

    def command_for(experiments, name, table):
        if args.engine == "docker":
            require(shutil.which("docker"), "Docker CLI is not installed/on PATH")
            return ["docker", "compose", "run", "--rm", "-T", "netlogo",
                    "/opt/netlogo/netlogo-headless.sh", "--model", docker_path(model),
                    "--setup-file", docker_path(experiments), "--experiment", name,
                    "--table", docker_path(table), "--threads", "1"]
        require(args.netlogo_home is not None, "Native engine requires --netlogo-home")
        home = args.netlogo_home.resolve()
        jars = home / "app"
        if not jars.is_dir():
            jars = home / "lib/app"
        require(jars.is_dir(), f"Cannot find NetLogo jars under {home}")
        java_home = os.environ.get("JAVA_HOME")
        java = str(Path(java_home) / "bin" / ("java.exe" if os.name == "nt" else "java")) if java_home else shutil.which("java")
        require(java is not None, "Java 17 is required for native tests")
        # Relative arguments avoid Windows Java 17 command-line code-page loss
        # when the checkout/output directory contains Vietnamese characters.
        local_setup = output / f"{name}-setup.xml"
        local_setup.write_bytes(experiments.read_bytes())
        return [java, "-Xmx1024m", "-Dfile.encoding=UTF-8", "-Djava.awt.headless=true",
                f"-Dnetlogo.extensions.dir={home / 'extensions'}",
                "--add-exports=java.base/java.lang=ALL-UNNAMED",
                "--add-exports=java.desktop/sun.awt=ALL-UNNAMED",
                "--add-exports=java.desktop/sun.java2d=ALL-UNNAMED",
                "-classpath", str(jars / "*"), "org.nlogo.headless.Main",
                "--model", os.path.relpath(model, output), "--setup-file", local_setup.name,
                "--experiment", name, "--table", table.name, "--threads", "1"]

    def run(experiments, name):
        print(f"RUN {name}", flush=True)
        table = output / f"{name}.csv"
        # Remove only this generated result to prevent a stale PASS from being reused.
        if table.exists():
            table.unlink()
        result = subprocess.run(command_for(experiments, name, table),
                                cwd=root if args.engine == "docker" else output,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                encoding="utf-8", errors="replace", timeout=600)
        (output / f"{name}.log").write_text(result.stdout, encoding="utf-8")
        if result.returncode != 0:
            print(result.stdout, end="")
            raise ValueError(f"{name}: process exit code {result.returncode}")
        require(table.is_file() and table.stat().st_size > 0, f"{name}: missing/empty CSV")
        return read_results(table)

    rows = run(suite, "t09-unit")
    expected = {f"T09-PASS-{index:02}" for index in range(1, 19)}
    markers = [row.get("model-status", "") for row in rows]
    require(len(rows) == 18 and set(markers) == expected,
            f"T09 assertions failed/incomplete: expected 18 unique PASS markers, got {markers}. See {output / 't09-unit.log'}")
    for row in rows:
        require("người quản lý" in row.get("trade-off-warning", ""),
                "T09 missing final decision note")
    print("PASS T09 unit assertions: 18/18", flush=True)

    rows = run(suite, "t09-content-smoke")
    require(len(rows) == 1, "Expected one T09 content smoke result")
    row = rows[0]
    require(row.get("model-status") == "T09-CONTENT-PASS", "T09 output content assertion failed")
    require(row.get("recommended-strategy", "") in row.get("recommendation-reason", "")
            and bool(row.get("recommended-strategy")), "Explanation missing recommended strategy")
    require("Đánh đổi" in row.get("trade-off-warning", "")
            and "người quản lý" in row.get("trade-off-warning", ""), "Warning missing trade-off/final decision note")
    print("PASS T09 real recommendation content (Peak, Balanced, seed 1)", flush=True)

    rows = run(original_experiments, "decision-engine-smoke")
    require(len(rows) == 1, "Expected one decision-engine-smoke result")
    row = rows[0]
    for field, count in [("length comparison-results", 3), ("length normalized-results", 3),
                         ("length strategy-ranking", 3), ("length decision-summary-data", 9)]:
        require(float(row.get(field, "nan")) == count, f"Unexpected {field}: {row.get(field)}")
    require(row.get("model-status") == "Done", "Comparison did not finish")
    require(row.get("is-comparing?", "").lower() == "false", "Comparison flag not reset")
    require(bool(row.get("recommended-strategy")), "No recommended strategy")
    print("PASS decision-engine-smoke: 3 strategies, 9 summary fields, Done", flush=True)
    print(f"ALL T09 TESTS PASSED. Results and logs: {output}", flush=True)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.SubprocessError) as error:
        print(f"FAIL T09: {error}", file=sys.stderr)
        sys.exit(1)
