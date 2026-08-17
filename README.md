# YOLO 2D Bot V6

V6 adds local occupancy grids, global map stitching, motion prediction, collision forecasting, and receding-horizon discrete MPC to the V5 visual-agent lab.

## Run

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python main.py --mode sim
```

YOLO mode:
```bash
python main.py --mode yolo --model models/best.pt --source 0 --tracker botsort.yaml
```

Keys: ESC quit, SPACE pause, D panel, G path, O local grid, M global map, P prediction, C collision, F relocalize, S screenshot, L log, R record.

This is a general computer-vision / planning experiment framework. It does not include anti-cheat evasion or stealth automation.
