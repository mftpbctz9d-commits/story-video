# pon: рисовка мультсериалов

Мультики, нарисованные кодом: Python, cairo, OpenCV, ffmpeg. 1080×1920, 30 кадров в секунду.

![Кадры из серий](primer.jpg)

| Номер | Серия | Стиль | Кадры | Реплики |
|---|---|---|---|---|
| 3, 4 | «Понятой», серии 3 и 4 | ретро | `sh3.py`, `sh4.py` | `lines.py` |
| 11 | «Один рубль», серия 1 | неон без контуров | `sh11.py` | `lines2.py` |
| 21 | «Пересчитай», серия 1 | бумажная вырезка | `sh21.py` | `lines2.py` |

Общее: `art.py` основа рисования, `ppl.py` персонажи «Понятого», `sets.py` фоны и предметы, `snd.py` звук, `mix.py` и `mix2.py` музыка и эффекты, `render.py` рендер, `go.sh` сборка, `au/` голоса, `fonts/` шрифты.

## Запуск

Папка должна лежать в `/home/claude/pon`: в `go.sh` этот путь прописан.

```
pip install cairocffi opencv-python-headless numpy scipy
mkdir -p ~/.fonts out scenes && cp fonts/*.ttf ~/.fonts/ && fc-cache -f
python3 render.py 4 one 62.6     # один кадр
python3 render.py 4 sheet 0 30   # лист кадров
python3 mix.py 3 4               # звук для 3 и 4; для остальных: python3 mix2.py 11 21
bash go.sh 4                     # вся серия, итог out/pon-4.mp4
```

Имена реплик общие на все `lines`-файлы, в новой серии они должны быть уникальными.
