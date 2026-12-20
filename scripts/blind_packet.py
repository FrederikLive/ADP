"""Randomize manually sanitized answers. Operator key stays outside the review packet."""
import argparse
import json
import re
import os
import secrets
from pathlib import Path
from evaluate import read


def prepare(cases):
    if not isinstance(cases, dict) or not cases:
        raise ValueError("empty cases")
    packet, key = {}, {}
    for case, source in cases.items():
        if not re.fullmatch(r"[A-Za-z0-9_-]+", case):
            raise ValueError("use neutral case IDs")
        if set(source) != {"task","core","helper"}:
            raise ValueError("need task and both answers")
        for value in source.values():
            if not isinstance(value, str) or not value.strip():
                raise ValueError("missing text")
            if re.search(r"(?i)optional_guidance|<arm>|<eval_root>|send_message|"
                         r"\b(?:sent|reported|forwarded)\b.{0,80}\b(?:caller|parent)\b",value):
                raise ValueError("review for assignment clues or missing answers")
        a,b = ("core","helper") if secrets.randbelow(2) else ("helper","core")
        packet[case] = {"task":source["task"],"Output_A":source[a],"Output_B":source[b]}
        key[case] = {"core":"Output_A" if a=="core" else "Output_B",
                     "helper":"Output_A" if a=="helper" else "Output_B"}
    return packet,key


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input",type=Path)
    parser.add_argument("--private-key",type=Path,required=True)
    args = parser.parse_args()
    packet,key = prepare(read(args.input))
    fd = os.open(args.private_key, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(key,f)
    print(json.dumps(packet,indent=2))
