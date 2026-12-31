#!/usr/bin/env python3
"""Compose the live contribution graph with a custom animated, detailed serpent."""
from pathlib import Path
import base64

source = Path("dist/github-contribution-grid-snake-dark.svg")
target = Path("dist/premium-contribution-snake.svg")
raw = source.read_bytes()
embedded = "data:image/svg+xml;base64," + base64.b64encode(raw).decode("ascii")

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="-16 -32 880 210" role="img" aria-labelledby="title desc">
<title id="title">Naveen's animated GitHub contribution serpent</title>
<desc id="desc">Live GitHub contribution activity with a custom emerald serpent illustration.</desc>
<defs>
  <linearGradient id="skin" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#b8ffe0"/><stop offset=".18" stop-color="#36d99a"/>
    <stop offset=".52" stop-color="#087b59"/><stop offset=".82" stop-color="#064735"/>
    <stop offset="1" stop-color="#021e1b"/>
  </linearGradient>
  <linearGradient id="belly" x1="0" y1="0" x2="0" y2="1">
    <stop stop-color="#d5ffe9"/><stop offset=".5" stop-color="#63d6a6"/><stop offset="1" stop-color="#147453"/>
  </linearGradient>
  <radialGradient id="head" cx=".32" cy=".22" r=".9">
    <stop stop-color="#b6ffe0"/><stop offset=".28" stop-color="#27c98c"/><stop offset=".7" stop-color="#08704f"/><stop offset="1" stop-color="#032c25"/>
  </radialGradient>
  <radialGradient id="eye"><stop stop-color="#fff7b0"/><stop offset=".3" stop-color="#e7ff72"/><stop offset=".55" stop-color="#76d94c"/><stop offset="1" stop-color="#092a1e"/></radialGradient>
  <pattern id="scales" width="13" height="10" patternUnits="userSpaceOnUse">
    <path d="M0 2 Q6.5 10 13 2" fill="none" stroke="#d0ffe9" stroke-opacity=".34" stroke-width="1.25"/>
    <path d="M-6.5 7 Q0 15 6.5 7 M6.5 7 Q13 15 19.5 7" fill="none" stroke="#001d17" stroke-opacity=".5" stroke-width="1"/>
    <circle cx="6.5" cy="2.5" r=".8" fill="#e4fff1" opacity=".55"/>
  </pattern>
  <filter id="glow" x="-50%" y="-100%" width="200%" height="300%">
    <feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
</defs>
<rect x="-16" y="-32" width="880" height="210" rx="12" fill="#07131b"/>
<image x="-16" y="-32" width="880" height="192" preserveAspectRatio="xMidYMid meet" href="{embedded}" xlink:href="{embedded}"/>
<!-- A long, sculpted body sits beneath the live activity grid. -->
<path d="M-8 157 C82 157 103 123 178 132 S275 169 351 151 S459 117 527 137 S634 166 699 144 S781 112 826 126"
      fill="none" stroke="#00150f" stroke-width="27" stroke-linecap="round" opacity=".9"/>
<path d="M-8 153 C82 153 103 119 178 128 S275 165 351 147 S459 113 527 133 S634 162 699 140 S781 108 826 122"
      fill="none" stroke="url(#skin)" stroke-width="22" stroke-linecap="round"/>
<path d="M-8 153 C82 153 103 119 178 128 S275 165 351 147 S459 113 527 133 S634 162 699 140 S781 108 826 122"
      fill="none" stroke="url(#scales)" stroke-width="19" stroke-linecap="round"/>
<path d="M-8 147 C82 147 103 113 178 122 S275 159 351 141 S459 107 527 127 S634 156 699 134 S781 102 826 116"
      fill="none" stroke="#e0fff1" stroke-opacity=".65" stroke-width="2.2" stroke-linecap="round"/>
<path d="M-8 160 C82 160 103 126 178 135 S275 172 351 154 S459 120 527 140 S634 169 699 147 S781 115 826 129"
      fill="none" stroke="#001b15" stroke-opacity=".65" stroke-width="3" stroke-linecap="round"/>
<!-- Head, raised slightly above the body. -->
<g transform="translate(815 120) rotate(-7)">
  <ellipse cx="5" cy="5" rx="29" ry="20" fill="#00150f" opacity=".85"/>
  <path d="M-22 -9 Q-8 -24 13 -18 Q34 -14 35 1 Q32 17 11 19 L-17 12 Q-29 4 -22 -9Z" fill="url(#head)" stroke="#b8ffe0" stroke-opacity=".75" stroke-width="1.5"/>
  <path d="M-18 -5 Q-2 -17 16 -12" fill="none" stroke="#e2fff1" stroke-opacity=".7" stroke-width="2.2" stroke-linecap="round"/>
  <path d="M-9 8 Q7 15 25 7" fill="none" stroke="#00281d" stroke-width="2" opacity=".8"/>
  <ellipse cx="8" cy="-6" rx="5.3" ry="6.2" fill="url(#eye)" stroke="#dffff0" stroke-width="1"/>
  <ellipse cx="9" cy="-6" rx="1.35" ry="4.3" fill="#07120c"/>
  <circle cx="10" cy="-8" r="1.2" fill="#fff"/>
  <ellipse cx="27" cy="3" rx="2" ry="1.2" fill="#001d15"/>
  <path d="M-15 -13 Q-2 -23 13 -18" fill="none" stroke="#d8fff0" stroke-opacity=".65" stroke-width="2"/>
</g>
<circle cx="811" cy="112" r="23" fill="none" stroke="#39e6a3" stroke-opacity=".5" stroke-width="2" filter="url(#glow)">
  <animate attributeName="r" values="20;26;20" dur="3.4s" repeatCount="indefinite"/>
  <animate attributeName="stroke-opacity" values=".18;.65;.18" dur="3.4s" repeatCount="indefinite"/>
</circle>
</svg>'''
target.write_text(svg, encoding="utf-8")
print(f"Created {target}")
