
import json, os
from typing import List
from .doc_loader import DocLoader
from .extractor import FieldExtractor
from .validator import validate_totals, add_confidence
from .json_builder import build_output

def run(input_path: str, output_dir: str) -> List[str]:
    os.makedirs(output_dir, exist_ok=True)
    dl = DocLoader()
    ex = FieldExtractor()
    out_files = []
    docs = dl.load(input_path)
    for d in docs:
        fields = ex.extract(d.pages)
        v = validate_totals(fields)
        conf = add_confidence(fields)
        out = build_output(d.path, fields, v, conf)
        out_path = os.path.join(output_dir, os.path.basename(d.path) + ".json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=2)
        out_files.append(out_path)
    return out_files

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()
    files = run(args.input, args.output)
    print("Wrote:", files)
