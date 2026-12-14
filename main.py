# Deadpan delivery is the whole performance here.
import os

detour = "my GPS rerouted me through a parade"
consequence = "the marching band adopted my car as its slowest float"
excuse = f"Sorry I'm late — {detour}, then {consequence}."

def deliver(text: str, cap: int = 200) -> str:
    if len(text) > cap:
        raise ValueError(f"excuse is {len(text)} chars; the cap is {cap}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return path


if __name__ == "__main__":
    deliver(excuse)
