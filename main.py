from pathlib import Path
from datetime import datetime

OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

shayari = [
    "खामोशी में भी एक आवाज़ होती है,",
    "हर मुस्कान के पीछे एक कहानी होती है।",
    "लोग समझते हैं हम खुश हैं बहुत,",
    "मगर दिल में भी कभी उदासी होती है।"
]

video_text = "\n".join(shayari)
output_file = OUTPUT_DIR / "shayari.txt"
output_file.write_text(video_text, encoding="utf-8")

print("Sad Shayari script ready!")
print(video_text)
print(f"\nSaved to: {output_file}")
