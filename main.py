from pathlib import Path
import sys

def write_entry(destination, text):
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode('utf-8'))

if __name__ == '__main__':
    text = "I optimized the church bells this week. All twelve strokes of noon now run in parallel. The village gets one hell of a one o'clock."
    destination = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    write_entry(destination, text)