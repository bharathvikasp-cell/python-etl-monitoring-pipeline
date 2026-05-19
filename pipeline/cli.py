import argparse
from dataclasses import asdict
import json

from pipeline.core.runner import run_pipeline


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run order ETL pipeline with validation and metrics.")
    subparsers = parser.add_subparsers(dest="command", required=True)
    run = subparsers.add_parser("run", help="Run the ETL pipeline")
    run.add_argument("--input", required=True)
    run.add_argument("--db", required=True)
    run.add_argument("--metrics", required=True)
    run.add_argument("--quarantine-dir", default="data/quarantine")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    metrics = run_pipeline(args.input, args.db, args.metrics, args.quarantine_dir)
    print(json.dumps(asdict(metrics), indent=2, default=str))


if __name__ == "__main__":
    main()
