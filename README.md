# RoomAcoustics

A small offline calculator for estimating room reverberation time from room dimensions and surface absorption coefficients. It uses the Sabine approximation and makes its assumptions visible.

![Acoustic decay illustration](assets/decay.svg)

## Model
The Sabine estimate is:

`RT60 = 0.161 × V / A`

where `V` is room volume in cubic metres and `A` is the total equivalent absorption area in square metres sabin.

## Input
Create `room.json`:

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

Each surface entry represents an area and an absorption coefficient between 0 and 1. You can split a room into as many surface entries as needed.

## Run
Requires Python 3.9+. No packages or network access.

```bash
python3 main.py room.json
python3 main.py room.json --json
python3 main.py --self-test
``

## Limitations
This is a simplified broadband estimate, not a room-acoustics simulation. Absorption changes with frequency; the Sabine model also assumes a sufficiently diffuse sound field. Use measured, frequency-specific data for serious acoustic design.

## License
MIT. See [LICENSE](LICENSE).
