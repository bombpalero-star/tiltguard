# Unwritten Tribes Studio

Nemokama video gamybos linija: kodas → animacija → balsas → muzika → MP4.

| Dalis | Įrankis |
|---|---|
| Animacija | HTML Canvas scenos (`ep*/scenes.js`) + `engine/lib.js` |
| Kadrų įrašymas | Playwright + ffmpeg (`engine/render.js`) |
| Balsas | Kokoro TTS, Apache 2.0 (`engine/vo.py`) |
| Muzika ir SFX | sintezė su numpy/scipy (`engine/sound.py`, `ep*/sound_design.py`) |

## Paleidimas (EP01)
```bash
PY=/home/user/tools/kokoro/venv/bin/python
$PY engine/vo.py ep01 am_michael 0.9        # balsas -> build/ep01/vo
node engine/timeline.js ep01                # laiko juosta pagal balso trukmes
node engine/render.js ep01 --preview 3,10   # kadrų peržiūra
node engine/render.js ep01                  # visas vaizdas
$PY ep01/sound_design.py                    # muzika + SFX + miksas
ffmpeg -i build/ep01/video_silent.mp4 -i build/ep01/mix.wav -af loudnorm=I=-14:TP=-1.5 -c:v copy -c:a aac -b:a 256k build/ep01/final.mp4
```

Kokoro įdiegimas: `pip install kokoro-onnx scipy soundfile`, modelis `kokoro-v1.0.onnx` + `voices-v1.0.bin` iš GitHub releases `thewh1teagle/kokoro-onnx` (model-files-v1.0).
