# Deadpan delivery is the whole performance here.
import os

detour = "my GPS rerouted me through a parade"
consequence = "the marching band adopted my car as its slowest float"
excuse = f"Sorry I'm late — {detour}, then {consequence}."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
    handle.write(excuse + "\n")
