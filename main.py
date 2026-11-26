import os

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
entry_text = "The Paperclip Maximizers — their hit 'I Would Walk 500 Miles (and Beyond, for Efficiency)' ends every show by converting the crowd into more Paperclip Maximizers."

os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry_text)
