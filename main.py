"""Wi-Fi Password Punchline Sprint — make.fun entry.

Writes one short joke about Wi-Fi passwords (118 characters). Pure standard
library, no network, deterministic output.
Output: 118 characters, under the 140-character cap.
"""

import os

TEXT = "Our guest network is called FBI Surveillance Van — the neighbours stopped stealing our Wi-Fi and started waving at it."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
