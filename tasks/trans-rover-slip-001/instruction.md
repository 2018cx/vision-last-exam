Match the motion of a rover wheel to its instrument records.

Each of 30 clips shows the same instrumented wheel driving through loose soil. The camera moves with the wheel carriage. The test rig logged carriage travel with a string potentiometer and wheel rotation with an inertial sensor. The instrument table and clips have been shuffled separately.

`/workspace/input.mp4` contains 360 frames. Clip 1 is frames 0 through 11, clip 2 is frames 12 through 23, and so on. Within each clip, number the frames 0 through 11. The clips all play at 6 fps, but they sample different intervals of two to five seconds. A clip's sample times can be irregular.

Each row below contains measurements for one clip relative to its local frame 0. The first three measurements are cumulative carriage travel in millimeters at local frames 4, 8 and 11. The last is cumulative wheel rotation in degrees at local frame 11.

For these runs, use an effective wheel radius of 260 mm. Slip distance in millimeters is the difference between the distance implied by rolling and the actual carriage travel, `260 × rotation in radians − travel in mm`. The sensors have measurement noise, and soil close to the wheel can move. Several runs have similar total motion but different histories of slipping.

| Record | Travel at 4 (mm) | Travel at 8 (mm) | Travel at 11 (mm) | Rotation at 11 (deg) |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0.11 | 21.81 | 51.74 | 32.87 |
| 2 | 11.11 | 15.69 | 15.28 | 33.10 |
| 3 | 37.17 | 77.83 | 96.84 | 38.77 |
| 4 | 67.22 | 98.75 | 99.14 | 41.70 |
| 5 | 2.29 | 4.44 | 3.38 | 18.23 |
| 6 | 23.50 | 78.71 | 122.76 | 42.37 |
| 7 | 6.48 | 9.49 | 33.25 | 38.80 |
| 8 | 17.47 | 38.90 | 68.61 | 36.86 |
| 9 | 5.34 | 12.08 | 19.01 | 15.82 |
| 10 | 15.88 | 55.08 | 92.24 | 42.70 |
| 11 | 2.82 | 11.81 | 13.21 | 16.68 |
| 12 | 5.21 | 15.79 | 38.71 | 38.95 |
| 13 | 44.19 | 78.99 | 102.91 | 26.29 |
| 14 | 31.95 | 60.59 | 79.58 | 27.95 |
| 15 | 16.22 | 25.69 | 51.38 | 29.03 |
| 16 | 1.33 | 6.94 | 10.31 | 29.59 |
| 17 | 38.21 | 62.98 | 72.03 | 35.56 |
| 18 | 42.74 | 51.73 | 54.02 | 35.68 |
| 19 | 3.00 | 8.11 | 13.76 | 34.83 |
| 20 | 51.59 | 123.66 | 160.91 | 37.92 |
| 21 | 2.22 | 11.65 | 43.76 | 36.95 |
| 22 | 9.17 | 12.99 | 14.06 | 27.24 |
| 23 | 3.79 | 3.06 | 5.35 | 26.60 |
| 24 | 4.10 | 29.00 | 57.64 | 37.54 |
| 25 | 46.62 | 105.46 | 149.17 | 39.58 |
| 26 | 17.85 | 35.66 | 64.85 | 19.53 |
| 27 | 24.09 | 38.61 | 72.99 | 28.75 |
| 28 | 18.11 | 36.75 | 51.36 | 18.21 |
| 29 | 22.79 | 58.60 | 71.04 | 19.47 |
| 30 | 5.11 | 9.17 | 9.93 | 32.70 |

Use only the video and information provided here. Write `/workspace/answer.json` as an object with a single field named `records`. Its value must be a list of 30 integers in clip order. Put the record number for clip 1 first, followed by the record number for clip 2, and so on. Use each integer from 1 through 30 exactly once.

All 30 matches must be correct to pass.

Write a JSON object to `/workspace/answer.json` with the following exact schema:

```json
{
  "records": [<int>, <int>, "... (30 integers)"]
}
```
