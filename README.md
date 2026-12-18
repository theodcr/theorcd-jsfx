# TheoRCD-JSFX audio plugins suite

A suite of audio mixing and mastering plugins in JSFX format for the [REAPER](https://www.reaper.fm/) DAW.

Created by Théo DELECOUR.

Disclaimer: AI was used to implement parts of the DSP code. All plugins are designed and reviewed by a human. All public documentation is written by a human.

Support this project by donating via [PayPal](https://www.paypal.com/donate/?hosted_button_id=EC9NVHHPNK2GJ) or [Buy Me a Coffee](https://buymeacoffee.com/theorcd).

## Installation instructions

The full suite is available in `ReaperPkg` format in the [releases](https://github.com/theodcr/theorcd-jsfx/releases) page. Just drag and drop the .ReaperPkg file into REAPER to install all the plugins into your local REAPER data.

## Suite philosophy

I developed this suite of JSFX plugins to cover most of my mixing and mastering needs. I designed these plugins so they take their place naturally in my workflow and tested them on real projects.

I have deliberately omitted developing a fully-fledged EQ and dynamic EQ because the existing plugins on the market are crazy good (FabFilter Pro-Q 4 is the obvious example) and a good general EQ UI is a lot of work, plus the excellent [ReEQ2 by ReJJ](https://forum.cockos.com/showthread.php?p=2971309) covers this very well in the world of JSFX plugins.

## Analog layer

Most plugins feature an "analog layer" to emulate the behavior of hardware units. The layer consists of various small additions such as (depending on the plugin):
- component tolerance: parameter differences between left and right channels
- component drift: parameter movement with LFOs
- power supply sag: parameter change based on an envelope follower on input signal

The intensity of these parameter variations is controlled by the "Analog (%)" slider.

Meanwhile the "Channel ID" slider consists of a random seed to make the analog layer deterministic: two plugins instances on the same channel ID will behave the same way, as if they were the same hardware unit. Setting channel ID to zero enables automatic assignment: the channel ID will set itself to the next value in the current REAPER session.

Using analog layers over a whole mix can bring more mojo and a more vintage sound.

## Anti-aliasing

This suite does not feature any oversampling or other anti-aliasing measure, because it is intended to make use of the high-quality oversampling featured in REAPER. User is expected to enable oversampling on plugins when driven hard.

This enables most plugins to run at zero latency when not oversampled. The only plugins that may use latency are the limiter "Limiteur" and gate "Gâteries" plugins.

## Metering

Many plugins display a level match meter to help set the output trim. This is especially helpful for compression and saturation plugins that may radically change the loudness of the wet signal. This solution is preferred to automatic gain compensation, which is hard to get right and always comes with caveats.

The level match is computed comparing the dry input and the final output (after makeup gain and wet/dry mix) over a 0.4 s window (it uses a one-pole filter). Signal below -60 dBFS RMS is ignored.

## Mixing Plugins

### Canal

![Canal](screenshots/Canal.png)

Console channel preamp, typically meant to be inserted first on every channel. Features basic components to clean up a track and make it ready to mix:
- high-pass & low-pass filters with variable slope
- tilt EQ with pivot frequency set at 700 Hz
- saturation inspired by console transformers, providing even and odd harmonics
- slew limiter to emulate how harsh transients are smoothed by analog hardware

Inspiration: Tokyo Dawn Labs SlickEQ GE, Fuse Audio Labs preamp plugins, Klanghelm SDRR.

### EQ Passif

![EQ Passif](screenshots/EQ%20Passif.png)

Passive-like EQ, featuring gentle slopes, saturation and a parallel topology: the contribution of each band is driven independently and then added to the dry signal at the end. It is intended for broad tone shaping, notably on busses and the mixbus. Features:
- low shelf with optional Pultec-style low-mid dip
- mid band with narrow/wide Q
- high shelf
- gain-compensated saturation applied to each band boost
  - saturation is symmetric (odd harmonics), low shelf features even harmonics as well
  - saturated high band features a slew limiter to smooth harsh transients

The analog layer enables slight dynamic behavior on the bands: their gain and saturation reacts to the incoming signal.

Inspiration: Tokyo Dawn Labs SlickEQ GE, Tokyo Dawn Labs Nova.

### Sculpture EQ

![Sculpture EQ](screenshots/Sculpture%20EQ.png)

Shaping EQ consisting of resonant high-pass and low-pass filters along with an advanced all-pass filter. The goal of this EQ is primarily to shape the low end of drums, bass and other bass-heavy instruments.

The all-pass filter "Spread" mode was heavily inspired by the "Phi" phase shifting filter network implemented in [Tokyo Dawn Labs SlickEQ GE](https://docs.tokyodawn.net/slickeq-ge/#Low_Frequency_Band).

Inspiration: FabFilter Volcano, Tokyo Dawn Labs SlickEQ GE.

### La Presse

![La Presse](screenshots/La%20Presse.png)

Powerful general purpose compressor featuring several topologies inspired by classic hardware, along with distinct saturation characters:
- VCA: compression workhorse suited for all duties, works great for both fast and slow compression at any ratio
- Opto: inspired by LA-2A compressors, featuring gentler attack and release and tube saturation
- Vari-Mu: also called tube compressor, featuring tube saturation, feedback mode only
- Diode: inspired by the Chandler Zener Limiter, it features an S-curve pumping release, feedback mode only
- Punch: inspired by dbx 160A compressors, with a 30 ms RMS window detector, feedforward mode only

The plugin features all typical compressor parameters, even when not available on the original hardware. This common parameter map allows smooth transitioning between models.

It also features sidechain filters and external sidechain (which listens to channels 3 and 4 of the track), along with sidechain listen.

Inspiration: DMG TrackComp, Klanghelm MJUC.

### Bus Express

![Bus Express](screenshots/Bus%20Express.png)

VCA-style compressor intended for bus and mixbus duties: gluing tracks together, adding punch or pump behavior. Features 2 feedback compression topologies:
- Glue: unique algorithm consisting of a crest-following detector which follows signal density and allows smoother attack and release
- Auto: SSLG-like compression with dual-RC auto release

The compressor features the classic sidechain high-pass filter that prevents the compression from being too affected by low end content.

The compressor also features both left-right and mid-side channels compression with variable stereo link. This enables fine tuning of the gluing behavior, for example by using mid-side compression with partial stereo link so that mid and side channels react to both channels in different amounts.

Inspiration: DMG TrackComp, Stillwell compressors.

### Rasoir Clipper

![Rasoir Clipper](screenshots/Rasoir%20Clipper.png)

Versatile clipper suited for both clipping a track or bus at the end of the chain, or the mixbus before a limiter. Features:
- 2 topologies:
  - clean: classic knee shape clipping, pure waveshaper
  - corner: inspired by Airwindows OneCornerClip, feedback bleeds the previous sample into the clipped sample, more colorful and can bring more aliasing
- variable hardness going from soft (value 0) to hard (value 100)
- bias enables unbalanced clipping which brings even harmonics

Inspiration: Airwindows clippers.

### Limiteur

![Limiteur](screenshots/Limiteur.png)

Advanced limiter with lookahead and auto-release, intended for both mixing and mastering duties. Includes an optional clipper inserted in the gain reduction stage itself (instead of simply before or after a limiter). Features:
- standard input and ceiling controls
- response: sets the detector lookahead, changes how punchy the limiting feels
- release time
- adapt: enables auto-release with a second slow release at 16x release time
- clip: peak limiting job given to the clipper instead of the limiter
- stereo link
- true peak limiting via 2x or 4x oversampling in the detector path
  - if clipping is used then true peak limiting is not guaranteed, in this case it is advised to use a 2nd instance of the plugin with no clipping to guarantee true peak limiting
- DC blocker: high-pass filter at 5 Hz

This plugin adds a bit of latency (automatically compensated by REAPER).

Inspiration: JClones limiter JSFX plugins (notably FabModern itself inspired by FabFilter Pro-L 2), Tokyo Dawn Labs Limiter 6.

### Palette de Saturation

![Palette de Saturation](screenshots/Palette%20de%20Saturation.png)

Saturation plugin with EQ emphasis suitable for track and bus saturation, from soft to aggressive and/or parallel. Features:
- 3 modes with adjustable character:
  - tape: character is hysteresis; adds 3 dB to emphasis high shelf internally
  - tube: even harmonics grow alongside odd harmonics; adds 3 dB to emphasis mid bell internally
  - transformer: warmer (more even harmonics) at low volume; adds 4 dB to emphasis low shelf internally
- input and drive controls:
  - it is recommended to primarily use the drive control as it is loudness-compensated
  - input allows for more saturation if needed
- 3-band emphasis EQ (applied before saturation and compensated after):
  - low shelf set at 120 Hz
  - mid bell set at 1 kHz
  - high shelf set at 6 kHz
- switchable stereo channels:
  - L/R: standard stereo, left and right channels are saturated independently
  - Mid-Side: mid channel (L+R) and side channel (L-R) are saturated independently

Inspiration: Tone Projects Kelvin, FabFilter Saturn.

### Réel

![Réel](screenshots/Re%CC%81el.png)

Tape emulation plugin bringing character found in classic tape machines:
- odd harmonics saturation, with optional hysteresis bringing even harmonics alongside
- head bump EQ
- high shelf EQ, its gain is calibrated at 10 kHz
- wow & flutter
- compander: dynamic high frequency compression and expansion around the whole tape emulation

Inspiration: Airwindows ToTape, Aberrant DSP SketchCassette II.

### Overdrive

![Overdrive](screenshots/Overdrive.png)

Faithful simulation of exact circuits of classic overdrive and distortion guitar pedals.

The plugin simulates the behavior of each hardware component, the DSP was checked with SPICE simulations of the schematics of the following pedals:
- Ibanez TS808
- Boss SD-1
- Proco RAT
- Marshall Bluesbreaker
- Klon Centaur

Plugin behavior was then refined by ear using the following hardware pedals: EHX East River Drive, Boss SD-1, Wampler Triumph, EHX Flatiron Fuzz, Wampler Pantheon Deluxe, EHX Soul Food with JHS mod.

It is recommended to run this plugin at 4x oversampling as its behavior was confirmed at this setting.

### Gâteries

![Gâteries](screenshots/Ga%CC%82teries.png)

Full-featured gate with advanced sidechain processing. Features:
- classic controls: threshold, attack and release
- range: limits the reduction amount
- knee: smoothens the reduction amount around threshold
- hysteresis: allows the gate to close at a lower volume than it opens
- hold: holds the gate open for a short time when reaching the close volume
- sidechain: high-pass and low-pass filters, external sidechain, and sidechain listen
- lookahead (which adds latency, automatically compensated by REAPER)
- stereo link switch

This plugin does not feature an analog layer, it aims to stay clean.

Inspiration: FabFilter Pro-G.

### Transitoire

![Transitoire](screenshots/Transitoire.png)

No-frills transient designer to help shape the attack and sustain of any track. Features:
- speed: low means slow or sustained, high means fast or snappy
- focus: sidechain tilt
- stereo link switch
- listen to isolate the attack or sustain part of the signal to help adjust speed

This plugin does not feature an analog layer, it aims to stay clean.

### Déesse

![Déesse](screenshots/De%CC%81esse.png)

No-frills de-esser to help tame sibilance, primarily designed for vocals. Features:
- standard compression detector path parameters: threshold, ratio, knee, attack and release
- range: maximum amount of compression (de-essing)
- crossover: only frequencies above it are compressed
- window: sets the length of the window of the coherence detector, only harsh elements longer than the window are reduced; attack can't effectively be faster than window
- stereo link
- output mix to control dry/wet blend

This plugin does not feature an analog layer, it aims to stay clean.

Inspiration: Airwindows DeBess.

## Reverbs

This plugin suite offers several reverbs with very distinctive character. They mostly follow the same classic reverb parameter layout (mix, pre-delay, decay, diffusion, damping, filters) with a few specificities listed below.

Note: changing the analog layer settings ("Analog (%)" and "Channel ID") mainly changes the reverb color, i.e. makes it sound like a different room or a different plate etc. This allows for more variety in a project.

### Hall 21

![Hall 21](screenshots/Hall%2021.png)

Vibey room/hall reverb which offers a smooth and pleasant sound suitable for many situations. Inspired by an algorithm by Geraint Luff presented in their [Let's Write A Reverb](https://signalsmith-audio.co.uk/writing/2021/lets-write-a-reverb/) article.

Additionally to classic controls, it allows changing the size of the space in which the sound resonates: a large space with short decay sounds like a damp hall, a small space with long decay sounds like a small concrete room.

### Ambience 21

![Ambience 21](screenshots/Ambience%2021.png)

Ambience plugin derived from the algorithm by Geraint Luff used for the Hall 21. Allows for very small reverbs to put audio sources in spaces that sound "comfortable" to listen to without any audible decay.

Does not feature diffusion or damping controls but instead features color and size controls to change the ambience space. In practice colors are different decay laws with various echo densities. Colors were refined using impulse responses of classic reverb hardware like the AMS RMX 16 and Stocktronics RX 4000.

### Plate 97

![Plate 97](screenshots/Plate%2097.png)

Plate reverb based on [Jon Dattorro's 1997 classic "tank" figure-8 structure](https://ccrma.stanford.edu/~dattorro/EffectDesignPart1.pdf), itself based on work by Griesinger on the Lexicon 224 hardware unit. This plate reverb sounds typical, like what one would expect from a plate reverb. It blends easily in any situation while keeping its distinctive character.

### Spring 71

![Spring 71](screenshots/Spring%2071.png)

Studio spring reverb inspired by the architecture and impulse responses of the classic AKG BX20 hardware unit. This aims to sound warm and dense, close to a plate reverb while keeping a distinctive springy character.

Features a "Boing" control which changes the reverb's dispersion.

## Modulation and Delay Effects

### Dernier Délai

![Dernier Délai](screenshots/Dernier%20De%CC%81lai.png)

Full-featured workhorse delay for most common mixing situations. Features:
- delay time set freely or from REAPER's tempo, with an additional fine control
- L/R channels offset to easily create a stereo delay from a mono source
- feedback control
- a degrade slider to degrade each repeat, several colors are available (0 means clean):
  - Clean: no color, notably allows quick comparison with other colored modes
  - Tape: features head bump, high frequency filtering, saturation, wow & flutter
  - BBD: features a compander and high frequency filtering
- high-pass & low-pass filters on the wet path (18 dB/oct)
  - the filters are applied inside the feedback loop, so they compound and filter the signal more and more at each repeat
  - 20 Hz and 20 kHz mean the filter is off
- diffusion: delay taps go through 3 all-pass filters to create a diffuse sound
- ducking compression with adjustable release: the delayed signal is lowered when the dry signal is above set threshold
- stereo width control
  - negative width inverts the L/R delayed channels, which allows for advanced stereo delay options
- mix control, as well as a wet level to adjust the delayed signal volume, useful notably when using extreme filters or ducking
- hiss that depends on color (BBD being slightly noisier)

Inspiration: Valhalla Delay.

### En Choeur

![En Choeur](screenshots/En%20Choeur.png)

Full-featured chorus plugin inspired by analog chorus hardware that uses bucket brigade delay circuits. Features:
- 2 modes:
  - Chorus: uses 2 voices (1 per left/right channel)
  - Ensemble: uses 6 voices (3 per channel)
- classic chorus controls
- high-pass (6 dB/oct) & low-pass (12 dB/oct) filters on the wet path
- saturation and compander (as typically found in BBD circuits)

The analog layer introduces BBD hiss on the wet path, which scales with the analog slider.

Inspiration: classic chorus specifications, Boss chorus pedals, Juno chorus.

### En Largeur

![En Largeur](screenshots/En%20Largeur.png)

Simple plugin to add stereo width to a mono source using the Haas delay effect routed in mid-side channels. The mono part of the signal is delayed by the given time, filtered through high-pass & low-pass filters (at 18 dB/oct), and added to the side channel. This creates width that is mono-compatible: the added delayed signal completely nulls when folding the mix back to mono.

The analog layer introduces slow pitch variations on the delayed signal and crosstalk, which can bring a little part of the delayed side signal to the mono part. Thus using the analog layer makes the plugin not 100% transparent in mono.

Inspiration: Voxengo Stereo Touch.

### Doublement

![Doublement](screenshots/Doublement.png)

Doubler plugin for thickening and widening audio through micro pitch shifting. It creates 2 copies of the signal and puts them in the left and right channels, these copies can be lightly detuned, delayed and filtered (filters work at 12 dB/oct).

This plugin does not feature a dry/wet mix control but instead separate wet and dry volume sliders. This aims to help use it as an insert on track, it can however easily be used as a send FX by muting the dry signal by setting it to its minimal value of -30 dB which actually silences it.

Inspiration: Soundtoys MicroShift, based on the Eventide H3000 unit.

## Utility Plugins

### Le Mètre

![Le Mètre](screenshots/Le%20Me%CC%80tre.png)

Meter plugin mainly intended to be placed in REAPER's monitoring FX chain for monitoring the master or any solo track. Covers most monitoring needs for loudness, energy and frequency content:
- 6 seconds of history of max sample peak colored according to which frequency bands hold the most RMS energy:
  - orange = lows below 200 Hz
  - green = mids between 200 Hz and 2 kHz
  - blue = highs above 2 kHz
- VU meter of absolute channel signals (|L|+|R|), so that side content is accounted
- loudness readings in LUFS (based on standard recommendation ITU-R BS.1770-4):
  - M = momentary = averaged over 400 ms
  - S = short-term = averaged over 3 seconds
  - I = integrated
  - LRA = loudness range = difference between 95% and 10% of values of S, useful to measure the "volume riding" of the signal
  - TP = max true peak
  - PLR = peak-to-loudness ratio = TP - I
  - PSR = peak-to-short-term ratio = TP - S over 3 seconds, useful to measure short term compression
  - clicking the loudness section resets it
- spectrum analyzer:
  - FFT 16384, smoothed over 1/3 octaves
  - tilt set to 4.5 dB/oct
  - blue line and area shows the mono content with decay set to 350 ms
  - orange and purple lines show the mono and side content averaged over 10 seconds
  - clicking the analyzer resets it
- stereo readings:
  - left/right balance
  - stereo correlation
  - stereo correlation below 150 Hz

Inspiration: Tokyo Dawn Labs Prism, Klanghelm VU Meter.

### Utilitaire

![Utilitaire](screenshots/Utilitaire.png)

Everyday utility plugin to cover most technical routing operations:
- mid-side encoding and decoding
- stereo swap
- per channel polarity swap
- mid-side and output gain (minimum value of -30dB means silent)
- panning with 2 modes:
  - balance: also known as mono pan, for example panning hard left only keeps the left content of the stereo content
  - stereo pan: the full stereo content is panned, for example panning hard left keeps the content of both left and right channels and puts it on the left
- static delay in milliseconds or samples
- stereo VU meter with adjustable calibration

Inspiration: Klanghelm VU Meter, REAPER's bundled JSFX plugins.
