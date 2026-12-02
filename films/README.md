# Films

Every folder here is a cinematic-film project: `script.json`, `photos.json`, an optional `map.json`,
`scene.py`, and the `assets/` `audio/` `out/` folders the scripts write into. Run everything from the
skill's `scripts/` folder and pass the project with `--project`:

```bash
S=skills/cinematic-film/scripts
python $S/make_beats.py   --project films/<name>
python $S/prep_assets.py  --project films/<name>
python $S/tts_say.py      --project films/<name>
python $S/split_takes.py  --project films/<name>
python $S/build_narration.py --project films/<name>
python $S/render.py       --project films/<name> --probe 1,7 --size 1280x720
python $S/render.py       --project films/<name> --size 1280x720 --out out/draft.mp4 --audio audio/narration.m4a
```

| Project | Title | Length | State |
| --- | --- | --- | --- |
| [vietnam-war-5min](vietnam-war-5min/) | Chiến tranh Việt Nam 1945–1975 | ~5 min | 66 lines, 11 chapters, rendered by `vietnam-film-5min.yml` |
| [vietnam-war](vietnam-war/) | Chiến tranh Việt Nam | ~60 s | 14 lines, rendered by `vietnam-film.yml` |
