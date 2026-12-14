# MR Uncensored — Python Art 🎨🐍

Python দিয়ে বানানো neon / rainbow animation art — turtle আর pygame দিয়ে, ধাপে ধাপে শেখার জন্য।
*Neon Python animation art made with turtle and pygame — small, complete, runnable pieces.*

Programming • Mobile Tricks • Website Settings • Uncommon Digital Tips

---

## ১. Rainbow Turtle Star ⭐

![Turtle Star](previews/turtle-star.png)

৫২০ বার ঘুরতে ঘুরতে রং বদলে তৈরি হয় এই তারার মতো rainbow pattern।

```bash
python turtle_star.py
```

কোনো extra package লাগবে না — `turtle` আর `colorsys` Python-এর সঙ্গেই থাকে।

## ২. Rainbow Turtle Spiral 🌀

![Turtle Spiral](previews/turtle-spiral.png)

একই কৌশল, আলাদা angle — ৬০০ ধাপে তৈরি spiral আকৃতি।

```bash
python turtle_spiral.py
```

## ৩. Mechanical Eye 👁️

![Mechanical Eye](previews/mechanical-eye.png)

pygame দিয়ে fullscreen animated mechanical iris — blade খোলে, core জ্বলে, HUD-তে iris % দেখায়।

```bash
pip install pygame
python mechanical_eye.py
```

Controls: **SPACE** = iris আবার খুলুন, **ESC** = বের হন।

---

## ফাইলগুলো

| ফাইল | কী করে | লাগবে |
|---|---|---|
| `turtle_star.py` | Rainbow তারা pattern | শুধু Python |
| `turtle_spiral.py` | Rainbow spiral pattern | শুধু Python |
| `mechanical_eye.py` | Animated mechanical iris | `pip install pygame` |
| `previews/` | প্রতিটির preview ছবি | — |

## নিজে বদলে দেখুন 🔧

- `range(520)` / `range(600)` বদলালে pattern কতটা ঘুরবে তা বদলাবে
- `h += 0.0025` বদলালে রং বদলের গতি বদলাবে
- `forward(150)` / `fd(100)` বদলালে আকৃতির আকার বদলাবে
- Mechanical Eye-তে `CYAN` / `PURPLE` রং বদলে নিজের theme বানান

---
প্রতিদিন এমন uncommon টিপস আর Python art পেতে follow করে রাখুন। ⭐ Star দিলে আরও এমন প্রজেক্ট আসবে!
