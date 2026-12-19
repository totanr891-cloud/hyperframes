# Voice fix for Fact TR and Roy TV voice-overs

Every voice-over MP3 for the **Fact TR** and **Roy TV** channels gets this pass
before editing, without being asked. AI voices made in chunks drift: some
sentences come out deeper, thinner or quieter, so the narrator seems to change.

```bash
python3 tools/voice-fix/voice_fix.py voice.mp3 voice_fixed.wav --report report.txt
```

What it does, without changing timing or speed (the output has the same length, sample for sample):

- splits at natural pauses, measures pitch, tone and level per sentence group
- the opening third is the reference voice
- pitch is never changed by default. With `--pitch`, pitch is measured on clearly
  voiced frames only and a group is pitch-corrected only if it drifted more than 4 semitones (formant preserved, 60 % of the
  drift, at most 2 semitones). A voice that only turns rough or creaky keeps
  its pitch and gets tone and level matching: shifting it made the narrator
  sound squeaky and wrong.
- 1/3-octave EQ match (±4 dB) and level match to the reference
- gentle compression, -14 LUFS, true peak -1.5 dBFS

Then read the report, listen to the corrected parts, and send the person a
preview of the fixed voice before the edit. Use the fixed WAV as the master voice.

Needs ffmpeg with librubberband and `pip install numpy scipy soundfile librosa`.
