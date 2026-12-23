#!/usr/bin/env bash
set -euo pipefail
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
cat > "$workspace/answer.json" <<'EOF'
{
  "visits": {
    "10": {
      "frame": 171,
      "covered": false,
      "offset_cm": [
        -25.43010145,
        -4.46450992,
        -17.70733242
      ]
    },
    "25": {
      "frame": 164,
      "covered": false,
      "offset_cm": [
        -16.57819257,
        4.31942168,
        -17.79818157
      ]
    },
    "40": {
      "frame": 154,
      "covered": true,
      "offset_cm": [
        -2.17167008,
        3.9266476,
        -13.43701519
      ]
    },
    "55": {
      "frame": 138,
      "covered": true,
      "offset_cm": [
        0.51117894,
        11.50753652,
        -0.7380608
      ]
    },
    "73": {
      "frame": 114,
      "covered": true,
      "offset_cm": [
        3.71226657,
        0.15797126,
        11.72642215
      ]
    },
    "124": {
      "frame": 68,
      "covered": true,
      "offset_cm": [
        1.76609574,
        -6.57576335,
        -12.33755327
      ]
    },
    "142": {
      "frame": 50,
      "covered": true,
      "offset_cm": [
        3.18610718,
        -9.51230391,
        2.476015
      ]
    },
    "154": {
      "frame": 42,
      "covered": true,
      "offset_cm": [
        -2.10636311,
        -7.15521169,
        10.83498069
      ]
    },
    "163": {
      "frame": 34,
      "covered": false,
      "offset_cm": [
        -5.12841426,
        -3.02601102,
        21.76612393
      ]
    },
    "172": {
      "frame": 5,
      "covered": false,
      "offset_cm": [
        20.99858447,
        -10.31503896,
        17.33905519
      ]
    }
  }
}
EOF
