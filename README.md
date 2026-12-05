# RoomAcoustics

An offline calculator for estimating room reverberation time from room dimensions and surface absorption coefficients, using the Sabine approximation.

![Reverberation decay](assets/activity.svg)

## Model
`RT60 = 0.161 × V / A`, where V is room volume in cubic metres and A is equivalent absorption area in square metres sabin.

## Input
Save as `room.json`:
```json
{
  "length": 5,
  "width": 4,
  "height": 2.5,
  "surfaces": [
    {"area": 50, "absorption": 0.15},
    {"area": 20, "absorption": 0.65},
    {"area": 10, "absorption": 0.35}
  ]
}
```
Each surface entry supplies area and a coefficient from 0 to 1. Split surfaces into separate entries when their materials differ.

## Run
Python 3.9+, no packages required:
```bash
python3 main.py room.json
python3 main.py room.json --json
python3 main.py --self-test
```

## Limitations
This is a simplified broadband estimate, not a room-acoustics simulation. Absorption changes with frequency and the Sabine model assumes a sufficiently diffuse sound field. Use measured frequency-specific data for detailed design.

## License
MIT. See [LICENSE](LICENSE).
