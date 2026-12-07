# Herald of Free Enterprise - soundtrack cue sheet

All sound is original: synthesized in numpy/scipy by `sfx_gen.py` / `instruments.py`, placed by `sfx.py` / `music.py`, mixed by `mix.py`.
Voice = `voice/voice.wav`, gain only (no EQ, no compression, no pitch).

## Files
| file | content |
|---|---|
| `mix.wav` | final mix, 48 kHz, stereo, 24-bit, 2,673,162 samples = 55.691 s |
| `stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at mix gain (they sum to the mix before the master limiter) |

## Master loudness (own BS.1770-4 meter)
- Integrated **-14.0 LUFS**, true peak **-1.2 dBTP**, LRA 2.2 LU, max momentary -8.2 LUFS, max short-term -11.8 LUFS
- Stems: voice -13.7 LUFS, music -24.3 LUFS, sfx -31.2 LUFS (voice gain +6.80 dB, same gain on every stem)
- Master limiter (4x oversampled look-ahead, ceiling -1.2 dBTP): max gain reduction 4.62 dB, active (>0.1 dB) on 15.76 % of samples, >0.5 dB on 6.90 %

ffmpeg ebur128 cross-check:
```
Summary:
  Integrated loudness:
    I:         -14.0 LUFS
    Threshold: -24.1 LUFS
  Loudness range:
    LRA:         2.2 LU
    Threshold: -34.1 LUFS
    LRA low:   -15.2 LUFS
    LRA high:  -13.1 LUFS
  True peak:
    Peak:       -1.2 dBFS
```

## Voice on top: per-section loudness (LUFS, integrated per stem, at mix gain)
bed = music + sfx. margin = voice - bed (integrated over the section). speech median / p10 = median and 10th percentile of the 400 ms momentary margin (voice - bed) over windows centred on spoken words.

| section (shots) | time s | voice | music | sfx | bed | margin LU | speech median LU | speech p10 LU |
|---|---|---|---|---|---|---|---|---|
| hook | 0.00-4.02 | -11.8 | -21.4 | -43.3 | -21.4 | 9.6 | 8.8 | 1.5 |
| setting | 4.02-13.01 | -13.6 | -24.0 | -30.9 | -24.4 | 10.8 | 9.7 | 4.5 |
| action | 13.01-27.42 | -13.5 | -23.5 | -36.2 | -24.3 | 10.8 | 15.6 | 5.7 |
| burst (dropout) | 27.42-34.75 | -14.6 | -24.5 | -28.5 | -23.5 | 8.9 | 7.2 | 3.2 |
| return | 34.75-37.12 | -13.3 | -25.3 | -29.8 | -24.0 | 10.7 | 9.4 | 4.7 |
| bowl | 37.12-47.43 | -14.4 | -25.9 | -36.7 | -25.5 | 11.1 | 10.3 | 4.2 |
| consequence | 47.43-51.98 | -14.8 | -25.4 | -42.0 | -25.3 | 10.6 | 11.0 | 7.3 |
| callback | 51.98-55.69 | -14.3 | -25.3 | -32.8 | -24.7 | 10.4 | 8.2 | 2.9 |

## Music map (original march, Bb major, 120 bpm: quarter note = footfall)
Music target per section, LU under the voice (after a -3 dB speech duck keyed from words.json): hook -9.5, setting -10.5, action -10.0, return -12.0, bowl -11.5, consequence -10.5, callback -11.0. Applied section gains (dB): hook -11.0, setting -9.0, action -7.9, return -7.4, bowl -10.5, consequence -8.9, callback -11.4, dropout -7.9.

Rides (music only, dB): 3.60-4.10 s -3.0, 26.80-27.40 s -3.0, 51.40-51.90 s -3.0 - so quiet sentence-final words stay on top and the band blooms in the gaps after them.

| time s | frame | music |
|---|---|---|
| 0.00 | 0 | hook: theme A1-A2 tutti, 7 whistlers, tuba/after-beats/snare; snare fill 3.0-3.95 under 'killed eight people.' |
| 6.90 | 207 | setting: theme A1-A2 light (glock + fife, tuba on 1/3, horns on 2/4, light snare) |
| 8.40 | 252 | full band: theme A3-A4 (cymbal) under the great vat holding thousands of barrels of porter |
| 16.00 | 480 | action: soft oompah as Crick watches the hoop, snare roll crescendo into the dead stop |
| 18.10 | 543 | DEAD STOP on the burst - music silent through the burst, the wave and the deadpan |
| 42.35 | 1270 | warm return: pad Bb - Eb/Bb - Bb - F7, soft low brass, vibes on 'Luckily, the brewery survived...' |
| 54.50 | 1635 | balloon: music-box theme A1 over the balloon analogy |
| 57.00 | 1710 | consequence: march returns soft, 6 whistlers, theme A1-A2 |
| 63.40 | 1902 | callback: relaxed swung version, laid-back vibes melody, walking pizzicato bass, brushes |
| 67.20 | 2016 | final Bb chord on 'drowned in beer', rings out, faded to silence at 67.60 |

## SFX events
Level convention: every EVENT has a naive level (LU vs the voice stem, as the event's max momentary loudness); applied = naive - 6 dB (standard mix rule) + distance/intensity offsets. BEDS are integrated loudness, not reduced. 'mix LUFS' = the event's max momentary loudness in the final mix (voice stem = -13.7 LUFS integrated).

| # | time s | frame | cue | what | naive LU | applied LU | mix LUFS | pan |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.0 | amb_farm (bed, integrated) | cold Arctic air: wind, sea, distant gulls (hook-setting) | -29 | -29.0 | -42.7 | +0.00 |
| 2 | 4.024 | 120.7 | family_murmur | passengers murmur on deck | -10 | -16.0 | -29.9 | +0.00 |
| 3 | 13.014 | 390.4 | warning_clank | vehicles aboard: car-deck clank | -7 | -13.0 | -26.7 | +0.00 |
| 4 | 22.083 | 662.5 | fall_whistle | bridge wind whoosh | -6 | -12.0 | -25.7 | +0.00 |
| 5 | 24.435 | 733.0 | hands_strain | no warning light: empty bridge whoosh | -10 | -16.0 | -29.7 | +0.00 |
| 6 | 27.422 | 822.7 | amb_blast (bed, integrated) | flooding water and hull rumble bed (pour-capsize) | -18 | -18.0 | -31.7 | +0.00 |
| 7 | 27.422 | 822.7 | impact_boom | water impact boom, then quiet | -12 | -18.0 | -31.7 | +0.00 |
| 8 | 27.422 | 822.7 | release_clank | bow wave pouring through open doors crash | -10 | -16.0 | -29.7 | +0.00 |
| 9 | 29.292 | 878.8 | exploded_hit | sandbank rest: wave and hull groan | -6 | -12.0 | -25.7 | +0.00 |
| 10 | 30.792 | 923.8 | house_wreck | sea settling against the capsized hull | -5 | -11.0 | -24.7 | +0.00 |
| 11 | 34.457 | 1033.7 | doors_smash | hushed sea, memorial quiet | -5 | -11.0 | -24.7 | +0.00 |
| 12 | 34.746 | 1042.4 | amb_farm2 (bed, integrated) | quiet sea returns (tray-reforms-memorial) | -30 | -30.0 | -43.7 | +0.00 |
| 13 | 34.746 | 1042.4 | cat_bell | tray of water clink | -16 | -22.0 | -35.7 | +0.20 |
| 14 | 34.746 | 1042.4 | empty_swell | tray water swell | -10 | -16.0 | -29.7 | +0.00 |
| 15 | 37.119 | 1113.6 | squeeze_creak | tray tilts, water sloshes | -9 | -15.0 | -28.7 | +0.00 |
| 16 | 43.565 | 1306.9 | empty_pop | tray flips soft splash pop | -5 | -11.0 | -24.7 | +0.00 |
| 17 | 47.434 | 1423.0 | survived_clank | bow doors closing, indicator clanks | -11 | -17.0 | -30.7 | +0.00 |
| 18 | 51.982 | 1559.5 | chickens_gone | hushed memorial murmur | -13 | -19.0 | -33.0 | +0.00 |
| 19 | 51.982 | 1559.5 | crater_steps | footsteps by the memorial | -16 | -22.0 | -35.7 | +0.00 |
| 20 | 52.782 | 1583.5 | theatre_step | quiet footstep 2/3 by the memorial | -16 | -22.0 | -35.7 | +0.20 |
| 21 | 53.582 | 1607.5 | theatre_step | quiet footstep 3/3 by the memorial | -16 | -22.0 | -35.7 | +0.00 |
| 22 | 54.791 | 1643.7 | final_chime | soft triangle chime on the final chord | -12 | -18.0 | -31.7 | +0.30 |
