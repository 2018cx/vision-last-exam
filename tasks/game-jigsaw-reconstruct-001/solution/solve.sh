#!/usr/bin/env bash
set -eu
# Frozen reference placements from the withheld completed board.
cat > "${VLE_WORKSPACE_DIR:-/workspace}/answer.json" <<'ANSWER'
{
  "pieces": [
    {
      "id": 1,
      "row": 20,
      "col": 4,
      "rotation": 270
    },
    {
      "id": 2,
      "row": 20,
      "col": 17,
      "rotation": 90
    },
    {
      "id": 3,
      "row": 15,
      "col": 1,
      "rotation": 0
    },
    {
      "id": 4,
      "row": 2,
      "col": 4,
      "rotation": 270
    },
    {
      "id": 5,
      "row": 3,
      "col": 7,
      "rotation": 270
    },
    {
      "id": 6,
      "row": 22,
      "col": 13,
      "rotation": 0
    },
    {
      "id": 7,
      "row": 21,
      "col": 9,
      "rotation": 270
    },
    {
      "id": 8,
      "row": 25,
      "col": 5,
      "rotation": 270
    },
    {
      "id": 9,
      "row": 14,
      "col": 2,
      "rotation": 270
    },
    {
      "id": 10,
      "row": 23,
      "col": 7,
      "rotation": 0
    },
    {
      "id": 11,
      "row": 23,
      "col": 10,
      "rotation": 90
    },
    {
      "id": 12,
      "row": 18,
      "col": 5,
      "rotation": 180
    },
    {
      "id": 13,
      "row": 13,
      "col": 4,
      "rotation": 180
    },
    {
      "id": 14,
      "row": 14,
      "col": 13,
      "rotation": 270
    },
    {
      "id": 15,
      "row": 14,
      "col": 10,
      "rotation": 0
    },
    {
      "id": 16,
      "row": 13,
      "col": 14,
      "rotation": 270
    },
    {
      "id": 17,
      "row": 2,
      "col": 13,
      "rotation": 0
    },
    {
      "id": 18,
      "row": 14,
      "col": 1,
      "rotation": 270
    },
    {
      "id": 19,
      "row": 24,
      "col": 11,
      "rotation": 0
    },
    {
      "id": 20,
      "row": 14,
      "col": 4,
      "rotation": 0
    },
    {
      "id": 21,
      "row": 7,
      "col": 17,
      "rotation": 180
    },
    {
      "id": 22,
      "row": 3,
      "col": 1,
      "rotation": 0
    },
    {
      "id": 23,
      "row": 5,
      "col": 3,
      "rotation": 90
    },
    {
      "id": 24,
      "row": 19,
      "col": 3,
      "rotation": 0
    },
    {
      "id": 25,
      "row": 3,
      "col": 2,
      "rotation": 180
    },
    {
      "id": 26,
      "row": 16,
      "col": 3,
      "rotation": 0
    },
    {
      "id": 27,
      "row": 15,
      "col": 3,
      "rotation": 0
    },
    {
      "id": 28,
      "row": 21,
      "col": 6,
      "rotation": 180
    },
    {
      "id": 29,
      "row": 17,
      "col": 14,
      "rotation": 0
    },
    {
      "id": 30,
      "row": 12,
      "col": 5,
      "rotation": 180
    }
  ]
}
ANSWER
