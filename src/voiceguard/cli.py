import argparse
import json
from pathlib import Path
from voiceguard.engine import audit_conversation


def main():
    parser = argparse.ArgumentParser(description="Audit a VoiceGuard JSON transcript")
    parser.add_argument("input", nargs="?", default="data/sample_conversations.json")
    parser.add_argument("--output", default="audit_report.json")
    args = parser.parse_args()
    conversations = json.loads(Path(args.input).read_text(encoding="utf-8"))
    reports = [audit_conversation(item["conversation_id"], item["turns"]).to_dict() for item in conversations]
    Path(args.output).write_text(json.dumps(reports, indent=2), encoding="utf-8")
    print(f"Audited {len(reports)} conversations. Report: {args.output}")
    print(f"Flagged: {sum(report['status'] == 'violation' for report in reports)}")

if __name__ == "__main__":
    main()
