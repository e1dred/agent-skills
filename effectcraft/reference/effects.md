# EffectCraft reference: effects — all 308 with what was proved

Part of the effectcraft skill. The short front page is `../SKILL.md`. How to apply, set, reorder and remove effects: `effect-commands.md`.

EffectCraft 0.27.0 ships **308 effects** in 21 categories (`effect.list`). This file lists every one with the state it was left in by a full headless test (one 320×180 frame per effect at 1 s, one or two parameters moved off default, mean-absolute pixel difference against a render of the same project without the effect, frame inspected):

- **visible** (253) — diff above 3.0 and the frame shows the effect.
- **subtle** (17) — diff 0.3 to 3.0: the change is there but small or thin-footprint at 320×180; each one was inspected.
- **no-change** (14) — diff ≈ 0: the effect needs input the base did not have; the missing input is named.
- **param-only** (24) — Audio (13), Expression Controls (9) and two face-measurement utilities: no picture changes; the parameters were read back with `prop.get`.

> Not re-checked: the per-effect rows below were proved before 0.27.0 on an earlier native binary; 40 of them were re-run later with the same diff and read-back. On 0.27.0 the list again has 308 ids, 0 added, 0 removed; 63 effects changed (62 gained parameters, `ec.color.cctoner` gained a `Solid` tone option). All 63 were rendered on the 0.27.0 Flatpak and the earlier native binary: 62 are pixel-identical and `ec.distort.ccpageturn` differs (0.178, a visible seam change); see `newer-commands.md`. `ec.channel.cccomposite` now lists `topLayer` (not yet exercised).

The **moved** column lists the parameters actually set (dotted or slashed ids as the command expects, for example `tweaking/intensity`, `stabilization/result`). Where it says **result**, the reply or the frame itself is the evidence.


## 3D Channel (9)

| id | name | status | diff | moved / proof |
|---|---|---|---|---|
| `ec.3d.channelextract` | 3D Channel Extract | no-change | 0.00 | channel=3, clampOutput=False — flat PNG layer has no depth/object-ID channels; output equals source |
| `ec.3d.instance3d` | 3D Layer Instance | visible | 67.46 | layer=4 — layer param must be a numeric layer id; the target is replaced by the referenced layer |
| `ec.3d.cryptomatte` | Cryptomatte | no-change | 0.00 | layer=0, display=1, matteOnly=True — needs Cryptomatte render passes (EXR); none in the base |
| `ec.3d.depthmatte` | Depth Matte | no-change | 0.00 | depth=100, feather=10, invert=True — needs a Z-depth channel; flat footage has none |
| `ec.3d.depthoffield` | Depth of Field | no-change | 0.00 | focalPlane=200, maximumRadius=30, focalPlaneThickness=100 — needs a Z-depth channel; flat footage has none |
| `ec.3d.extractor` | EXtractoR | visible | 105.38 | red=B, green=R, blue=G, whitePoint=1, clip=True |
| `ec.3d.fog3d` | Fog 3D | no-change | 0.00 | fogColor=[0.2, 0.4, 1, 1], fogEndDepth=200, fogOpacity=100 — needs 3D depth data; no effect on a flat 2D layer |
| `ec.3d.idmatte` | ID Matte | no-change | 0.00 | auxChannel=0, idSelection=1, feather=5 — needs an object-ID pass; flat footage has none |
| `ec.3d.identifier` | IDentifier | no-change | 0.00 | channelType=0, display=1, id=3 — needs an object-ID pass; flat footage has none |

## Audio (13)

| id | name | status | diff | moved / proof |
|---|---|---|---|---|
| `ec.audio.backwards` | Backwards | param-only | — | swapChannels=True |
| `ec.audio.basstreble` | Bass & Treble | param-only | — | bass=60, treble=-40 |
| `ec.audio.compressor` | Compressor | param-only | — | threshold=-30, ratio=10 |
| `ec.audio.delay` | Delay | param-only | — | delayTime=250, feedback=70 |
| `ec.audio.distortion` | Distortion | param-only | — | distortionType=2, drive=80 |
| `ec.audio.flangechorus` | Flange & Chorus | param-only | — | voices=4, modulationDepth=80 |
| `ec.audio.gate` | Gate | param-only | — | threshold=-30, hold=100 |
| `ec.audio.highlowpass` | High-Low Pass | param-only | — | filterOptions=1, cutoffFrequency=800 |
| `ec.audio.modulator` | Modulator | param-only | — | modulationType=1, modulationRate=30, modulationDepth=50 |
| `ec.audio.parametriceq` | Parametric EQ | param-only | — | band1BoostCut=20, band2Enable=True, band2BoostCut=-18 |
| `ec.audio.reverb` | Reverb | param-only | — | reverbTime=2000, wetOut=80 |
| `ec.audio.stereomixer` | Stereo Mixer | param-only | — | leftPan=-100, rightPan=100, leftLevel=200 |
| `ec.audio.tone` | Tone | param-only | — | waveformOptions=2, frequency1=220, level=60 |

## Blur & Sharpen (16)

| id | name | status | diff | moved / proof |
|---|---|---|---|---|
| `ec.blur.bilateral` | Bilateral Blur | subtle | 0.69 | radius=20, threshold=20 — radius 20 / threshold 20 smooths gently; small mean diff but visible on close look |
| `ec.blur.cameralens` | Camera Lens Blur | visible | 14.94 | blurRadius=30, irisProperties/irisShape=1 |
| `ec.blur.camerashakedeblur` | Camera-Shake Deblur | subtle | 1.75 | strength=150, searchRange=16 — deblur estimate; subtle on the synthetic clip |
| `ec.blur.channel` | Channel Blur | visible | 4.51 | redBlurriness=25, greenBlurriness=0, blueBlurriness=0 |
| `ec.blur.compound` | Compound Blur | visible | 13.91 | blurLayer=4, maximumBlur=50 |
| `ec.blur.cccross` | Cross Blur | visible | 16.69 | radiusX=30, radiusY=30 |
| `ec.blur.directional` | Directional Blur | visible | 11.36 | direction=45, length=40 |
| `ec.blur.fastbox` | Fast Box Blur | visible | 15.69 | radius=10, iterations=5 |
| `ec.blur.ccradialfast` | Fast Radial Blur | visible | 57.82 | amount=100, zoom=1 |
| `ec.blur.gaussian` | Gaussian Blur | visible | 12.13 | blurriness=20 |
| `ec.blur.radial` | Radial Blur | visible | 11.46 | amount=30, type=1 |
| `ec.blur.sharpen` | Sharpen | visible | 3.62 | amount=400 |
| `ec.blur.smart` | Smart Blur | visible | 3.30 | radius=10, threshold=30 |
| `ec.blur.unsharp` | Unsharp Mask | visible | 11.70 | amount=300, radius=10 |
| `ec.blur.ccradial` | Variable Radial Blur | visible | 13.30 | type=2, amount=50 |
| `ec.blur.ccvector` | Vector Blur | visible | 4.67 | type=1, amount=50 |

## Channel (13)

| id | name | status | diff | moved / proof |
|---|---|---|---|---|
| `ec.channel.arithmetic` | Arithmetic | visible | 44.18 | operator=3, redValue=128, greenValue=64 |
| `ec.channel.blend` | Blend | visible | 63.73 | blendWithLayer=4, mode=1, blendWithOriginal=0 |
| `ec.channel.calculations` | Calculations | visible | 76.79 | inputChannel=1, secondLayer=4, secondLayerChannel=2, blendingMode=3 |
| `ec.channel.combiner` | Channel Combiner | visible | 99.51 | from=1, to=0, invert=True |
| `ec.channel.compoundarithmetic` | Compound Arithmetic | visible | 86.30 | secondSource=4, operator=1, operateOnChannels=1 |
| `ec.channel.invert` | Invert | visible | 130.42 | channel=0, blend=0 |
| `ec.channel.minimax` | Minimax | visible | 5.62 | operation=0, radius=5, channel=4 |
| `ec.channel.removecolormatting` | Remove Color Matting | no-change | 0.00 | backgroundColor=[1, 0, 0, 1] — layer alpha is solid (nothing color-matted); no-op |
| `ec.channel.setchannels` | Set Channels | visible | 105.38 | setRedTo=1, setGreenTo=2, setBlueTo=0 |
| `ec.channel.setmatte` | Set Matte | visible | 32.59 | takeMatteFromLayer=4, takeMatteFrom=4 |
| `ec.channel.shiftchannels` | Shift Channels | visible | 53.04 | takeRedFrom=1, takeGreenFrom=2, takeBlueFrom=0 |
| `ec.channel.solidcomposite` | Solid Composite | visible | 27.97 | color=[1, 0.5, 0, 1], opacity=50, blendingMode=3 |
| `ec.channel.cccomposite` | Source Composite | no-change | 0.00 | opacity=50, compositeOriginal=13 — no source-layer param; compositing the layer with itself is a no-op |

## Color Correction (40)

| id | name | status | diff | moved / proof |
|---|---|---|---|---|
| `ec.color.autocolor` | Auto Color | visible | 36.68 | blackClip=2, whiteClip=2 |
| `ec.color.autocontrast` | Auto Contrast | visible | 38.36 | blackClip=5, whiteClip=5 |
| `ec.color.autolevels` | Auto Levels | visible | 37.30 | blackClip=2, whiteClip=2 |
| `ec.color.blackwhite` | Black & White | visible | 58.21 | tintColor=[0.9, 0.15, 0.15, 1] |
| `ec.color.brightnesscontrast` | Brightness & Contrast | visible | 49.35 | brightness=97.5, contrast=65 |
| `ec.color.broadcast` | Broadcast Colors | visible | 35.46 | howToMakeSafe=2, maxSignal=100 |
| `ec.color.changecolor` | Change Color | visible | 18.75 | saturationTransform=65, hueTransform=117 |
| `ec.color.changetocolor` | Change to Color | visible | 70.24 | toleranceGroup/saturation=82.5, toleranceGroup/hue=60 |
| `ec.color.channelmixer` | Channel Mixer | visible | 70.95 | rr=-150, gg=40 |
| `ec.color.cccoloroffset` | Channel Offset | visible | 4.64 | redPhase=0.25, greenPhase=0.1 — phase shift on R/G channels; strip and edges shifted |
| `ec.color.colorbalance` | Color Balance | visible | 11.77 | shadowRed=80, hiBlue=-80 |
| `ec.color.colorbalancehls` | Color Balance (HLS) | visible | 80.98 | saturation=65, lightness=65 |
| `ec.color.lumetri` | Color Grading | visible | 31.99 | creative/lookIntensity=165, vignette/vignetteAmount=3.25 |
| `ec.color.colorlink` | Color Link | visible | 45.38 | sampleSource=5, opacity=35 |
| `ec.color.cccolorneutralizer` | Color Neutralizer | visible | 9.95 | contrast=65, blendWOriginal=65 |
| `ec.color.colorstabilizer` | Color Stabilizer | visible | 3.69 | stabilize=1, referenceFrame=0.5 — brightness stabilization on the moving clip (reference frame 0.5 s) |
| `ec.color.colorama` | Colorama | visible | 133.97 | pixelSelection/matchingSoftness=65, pixelSelection/matchingTolerance=65 |
| `ec.color.cckernel` | Convolution Kernel | visible | 78.46 | scale=2.95 |
| `ec.color.curves` | Curves | visible | 36.88 | rgb=0,0 0.5,0.75 1,1 |
| `ec.color.equalize` | Equalize | visible | 30.04 | style=0, amount=100 |
| `ec.color.exposure` | Exposure | visible | 65.73 | master/exposure=2.6, red/redExposure=2.6 |
| `ec.color.gammapedestalgain` | Gamma/Pedestal/Gain | visible | 11.24 | redGamma=2.95, redGain=1.65 |
| `ec.color.huesaturation` | Hue/Saturation | visible | 9.10 | saturation=65, redsSaturation=65 |
| `ec.color.leavecolor` | Leave Color | visible | 22.83 | amount=65, edgeSoftness=65 |
| `ec.color.levels` | Levels | visible | 59.39 | gamma=2.3, redGamma=2.3 |
| `ec.color.levelsic` | Levels (Individual Controls) | visible | 59.39 | rgb/rgbGamma=2.3, red/redGamma=2.3 |
| `ec.color.cctoner` | Multi-Tone Tint | visible | 21.31 | blend=65 |
| `ec.color.ociocdl` | OCIO CDL Transform | visible | 38.72 | saturation=2.95, style=1 |
| `ec.color.ociocolorspace` | OCIO Color Space Transform | visible | 46.07 | result |
| `ec.color.ociodisplay` | OCIO Display Transform | visible | 46.07 | result |
| `ec.color.ociofile` | OCIO File Transform | visible | 37.15 | file=work/test.cc, interpolation=2 |
| `ec.color.ociolook` | OCIO Look Transform | visible | 29.35 | look=4 |
| `ec.color.psarbitrarymap` | PS Arbitrary Map | visible | 111.12 | phase=166, applyPhaseMapToAlpha=True |
| `ec.color.photofilter` | Photo Filter | visible | 31.47 | density=73.8, color=[0.9, 0.15, 0.15, 1] |
| `ec.color.selectivecolor` | Selective Color | visible | 7.71 | method=1, details/reds/redsCyan=80 |
| `ec.color.shadowhighlight` | Shadow/Highlight | visible | 6.82 | autoAmounts=False, shadowAmount=82 |
| `ec.color.tint` | Tint | visible | 19.76 | amount=35 |
| `ec.color.tritone` | Tritone | visible | 21.06 | blend=65 |
| `ec.color.vibrance` | Vibrance | visible | 17.43 | vibrance=65, saturation=65 |
| `ec.color.videolimiter` | Video Limiter | visible | 37.98 | clipLevel=0, gamutWarning=True |

## Distort (39)

| id | name | status | diff | moved / proof |
|---|---|---|---|---|
| `ec.distort.bezierwarp` | Bezier Warp | visible | 22.70 | topLeftVertex=[0.3, 0.32], topLeftTangent=[0.3, 0.32] |
| `ec.distort.bulge` | Bulge | visible | 69.38 | hradius=667.5, vradius=667.5 |
| `ec.distort.cornerpin` | Corner Pin | visible | 88.17 | ul=[60, 50], ur=[560, 70], ll=[40, 320], lr=[600, 290] |
| `ec.distort.upscale` | Detail-preserving Upscale | visible | 73.42 | scale=295, detail=72 |
| `ec.distort.ccsmear` | Directional Smear | visible | 61.19 | radius=277.5, from=[0.3, 0.32] |
| `ec.distort.displacementmap` | Displacement Map | visible | 16.20 | displacementMapLayer=52, displacementMapBehavior=2 |
| `ec.distort.ccflomotion` | Dual Lens Warp | visible | 37.74 | amount1=-47.5, amount2=47.5 |
| `ec.distort.ccsplit2` | Dual Split Warp | visible | 61.11 | split1=200, split2=800 |
| `ec.distort.ccbender` | Flexible Bend | visible | 30.57 | amount=65, adjustToDistance=True |
| `ec.distort.cclens` | Lens Distortion | visible | 85.65 | size=147.5, center=[0.3, 0.32] |
| `ec.distort.liquify` | Liquify | visible | 9.35 | distortionPercentage=150 |
| `ec.distort.magnify` | Magnify | visible | 4.55 | size=150, magnification=300, center=[0.45, 0.55] |
| `ec.distort.meshwarp` | Mesh Warp | no-change | 0.00 | result — Mesh Warp needs an edited mesh grid (the `mesh` param is a serialized string set in the viewer); rows/columns/quality alone redraw nothing *… |
| `ec.distort.mirror` | Mirror | visible | 49.82 | center=[320, 180], angle=45 |
| `ec.distort.offset` | Offset | visible | 35.40 | shift=[0.3, 0.32], blend=65 — layer shifted and blended (Shift 0.3,-0.2) |
| `ec.distort.opticscompensation` | Optics Compensation | visible | 36.09 | fieldOfView=90, optimalPixels=True |
| `ec.distort.ccblobbylize` | Organic Displacement | visible | 44.30 | lightIntensity=165, lightHeight=22.8 |
| `ec.distort.ccpageturn` | Page Curl | visible | 7.73 | foldRadius=137, backPageOpacity=26.2 |
| `ec.distort.ccpowerpin` | Perspective Pin | visible | 89.30 | topLeft=[70, 60], topRight=[560, 80], bottomLeft=[50, 320], bottomRight=[600, 300] |
| `ec.distort.polar` | Polar Coordinates | visible | 107.48 | interpolation=100, conversion=1 |
| `ec.distort.ccripplepulse` | Pulsed Ripple | visible | 22.73 | pulseLevel=400, amplitude=300, center=[0.4, 0.45] |
| `ec.distort.puppet` | Puppet | subtle | 0.79 | refinement=80 — pin drag (puppet.addPin/movePin to 0.25,0.28) visibly pinches the left circle; local deformation keeps the mean diff low |
| `ec.distort.reshape` | Reshape | visible | 41.37 | sourceMask=1, destinationMask=2 |
| `ec.distort.ripple` | Ripple | visible | 6.19 | radius=82.5, waveWidth=72 |
| `ec.distort.rollingshutterrepair` | Rolling Shutter Repair | subtle | 0.73 | rollingShutterRate=100, advanced/detailedAnalysis=True — noise-level change on the synthetic clip; no visible repair at rate 100 |
| `ec.distort.cctiler` | Scaled Tiles | visible | 66.73 | scale=147.5, center=[0.3, 0.32] |
| `ec.distort.ccslant` | Slant | visible | 79.99 | slant=65, height=165 |
| `ec.distort.smear` | Smear | subtle | 1.21 | sourceMask=1, boundaryMask=1, maskOffset=[0.6, 0.45], percent=100 — masked layer's boundary is smeared sideways (maskOffset 0.45,0.35); edge-only cha… |
| `ec.distort.spherize` | Spherize | visible | 70.97 | radius=1625, center=[0.3, 0.32] |
| `ec.distort.ccsplit` | Split Warp | visible | 63.59 | split=500 |
| `ec.distort.ccgriddler` | Tile Grid | visible | 22.06 | horizontalScale=295, verticalScale=295 |
| `ec.distort.transform` | Transform | visible | 60.84 | scaleWidth=150, scaleHeight=120, rotation=20 |
| `ec.distort.turbulentdisplace` | Turbulent Displace | visible | 29.98 | amount=-112.5, size=295 |
| `ec.distort.twirl` | Twirl | visible | 69.50 | angle=150, radius=60 |
| `ec.distort.twirllegacy` | Twirl (Legacy) | visible | 6.02 | angle=150, radius=60 |
| `ec.distort.ccbendit` | Two-Point Bend | visible | 54.88 | bend=60 |
| `ec.distort.warp` | Warp | visible | 79.03 | bend=65, horizontalDistortion=65 |
| `ec.distort.warpstabilizer` | Warp Stabilizer | visible | 69.82 | stabilization/result=1, stabilization/smoothness=100 |
| `ec.distort.wavewarp` | Wave Warp | visible | 49.08 | height=-62, width=339 |

## Expression Controls (9)

| id | name | status | diff | moved / proof |
|---|---|---|---|---|
| `ec.control.point3d` | 3D Point Control | param-only | — | point=[100, 200, 300] |
| `ec.control.angle` | Angle Control | param-only | — | angle=45 |
| `ec.control.checkbox` | Checkbox Control | param-only | — | checkbox=True |
| `ec.control.color` | Color Control | param-only | — | color=[0, 1, 0, 1] |
| `ec.control.dropdown` | Dropdown Menu Control | param-only | — | menu=2 |
| `ec.control.layer` | Layer Control | param-only | — | layer=4 |
| `ec.control.point` | Point Control | param-only | — | point=[0.25, 0.75] |
| `ec.control.slider` | Slider Control | param-only | — | slider=50 |
| `ec.control.stereo3d` | Stereo 3D Controls | param-only | — | configuration=1, sceneDepth=10 |

## Generate (26)

| id | name | status | diff | moved / proof |
|---|---|---|---|---|
| `ec.generate.fourcolor` | 4-Color Gradient | visible | 102.36 | jitter=65, opacity=35 |
| `ec.generate.advancedlightning` | Advanced Lightning | visible | 15.68 | expertSettings/forkStrength=82.5, coreSettings/coreRadius=14.1 |
| `ec.generate.audiospectrum` | Audio Spectrum | visible | 129.13 | audioLayer=75, maximumHeight=220, audioOffset=0.2 |
| `ec.generate.audiowaveform` | Audio Waveform | visible | 126.94 | audioLayer=75, maximumHeight=220, thickness=6 |
| `ec.generate.beam` | Beam | visible | 17.83 | length=100, time=50, startThickness=120, endThickness=120 |
| `ec.generate.cellpattern` | Cell Pattern | visible | 109.68 | contrast=300, size=90, disperse=0.9 |
| `ec.generate.checkerboard` | Checkerboard | visible | 128.24 | sizeFrom=2, width=282.4 |
| `ec.generate.circle` | Circle | visible | 121.80 | radius=80, color=[0.2, 0.8, 1, 1], feather/feather=20 |
| `ec.generate.ellipse` | Ellipse | visible | 129.04 | insideColor=[0.9, 0.25, 0.2, 1], outsideColor=[0.1, 0.12, 0.35, 1], thickness=20, softness=8 |
| `ec.generate.eyedropperfill` | Eyedropper Fill | visible | 118.25 | sampleRadius=65, samplePoint=[0.4, 0.42] |
| `ec.generate.fill` | Fill | visible | 125.78 | horizontalFeather=65, verticalFeather=65 |
| `ec.generate.fractal` | Fractal | visible | 86.30 | mandelbrot/mandelbrotMagnification=19.5, julia/juliaMagnification=19.5 |
| `ec.generate.gradientramp` | Gradient Ramp | visible | 118.62 | startColor=[1, 0, 0, 1], endColor=[0, 0, 1, 1], scatter=0, start=[0.2, 0.2] |
| `ec.generate.grid` | Grid | visible | 125.91 | sizeFrom=2, width=282.4 |
| `ec.generate.lensflare` | Lens Flare | visible | 26.60 | flareBrightness=230, lensType=2 |
| `ec.generate.cclightrays` | Light Rays | visible | 8.31 | intensity=60, radius=40, shape=1 |
| `ec.generate.cclightsweep` | Light Sweep | visible | 7.93 | sweepIntensity=147.5, edgeIntensity=165 |
| `ec.generate.ccgluegun` | Paint Beads | visible | 122.86 | style=1, density=32, strength=100, strokeWidth=120 |
| `ec.generate.paintbucket` | Paint Bucket | visible | 13.96 | spreadRadius=14.1, featherSoftness=36 |
| `ec.generate.cclightburst` | Radial Light Burst | visible | 84.50 | intensity=165, center=[0.4, 0.42] |
| `ec.generate.radiowaves` | Radio Waves | visible | 12.96 | imageContour/valueThreshold=45, waveStroke/startWidth=66.8 |
| `ec.generate.scribble` | Scribble | visible | 52.01 | mask=1, color=[1, 1, 0.2, 1], strokeWidth=6 |
| `ec.generate.stroke` | Stroke | visible | 4.85 | allMasks=True, color=[1, 0.3, 0.1, 1], brushSize=12 |
| `ec.generate.vegas` | Vegas | subtle | 1.35 | stroke=0, inputLayer=6, channel=1, threshold=20 — neon strokes traced along the shape edges of the Input Layer |
| `ec.generate.ccthreads` | Woven Threads | visible | 38.41 | width=147.5, height=147.5 |
| `ec.generate.writeon` | Write-on | visible | 3.47 | brushSize=100, paintStyle=0 — paints one dab at the keyed Brush Position (two keys 0 s / 2 s); no trail without per-frame keys |

## Immersive Video (12)

| id | name | status | diff | moved / proof |
|---|---|---|---|---|
| `ec.vr.blur` | VR Blur | visible | 21.29 | blurriness=50 |
| `ec.vr.chromaticaberrations` | VR Chromatic Aberrations | visible | 5.31 | aberrationRed=50, aberrationBlue=-50, falloff=50 |
| `ec.vr.colorgradients` | VR Color Gradients | visible | 119.76 | opacity=100, blend=5 |
| `ec.vr.converter` | VR Converter | visible | 34.05 | sourceProjection=1, targetProjection=0, sourceHorizontalFov=90 |
| `ec.vr.denoise` | VR De-Noise | subtle | 2.04 | noiseLevel=80, detail=50 — clean source, so a light denoise (noiseLevel 80) |
| `ec.vr.digitalglitch` | VR Digital Glitch | visible | 16.80 | masterAmplitude=200, distortionRate=20 |
| `ec.vr.fractalnoise` | VR Fractal Noise | visible | 80.64 | contrast=300, complexity=10 |
| `ec.vr.glow` | VR Glow | visible | 44.00 | luminanceThreshold=30, glowRadius=100 |
| `ec.vr.planetosphere` | VR Plane to Sphere | visible | 59.86 | scale=60, pan=45, tilt=20 |
| `ec.vr.rotatesphere` | VR Rotate Sphere | visible | 36.59 | pan=45, tilt=20 |
| `ec.vr.sharpen` | VR Sharpen | visible | 5.05 | sharpenAmount=100 |
| `ec.vr.spheretoplane` | VR Sphere to Plane | visible | 45.79 | horizontalFov=60, pan=30 |

## Keying (12)

| id | name | status | diff | moved / proof |
|---|---|---|---|---|
| `ec.key.advancedspill` | Advanced Spill Suppressor | visible | 50.53 | method=0, suppression=150, ultraSettings/keyColor=[0, 1, 0, 1], ultraSettings/tolerance=80 |
| `ec.key.colordifference` | Color Difference Key | visible | 47.64 | view=7, keyColor=[0, 1, 0, 1], partialAInWhite=200 |
| `ec.key.colorrange` | Color Range | visible | 89.16 | fuzziness=80 |
| `ec.key.differencematte` | Difference Matte | subtle | 0.62 | differenceLayer=4, matchingTolerance=30 — tolerance 30 keys only a sliver (gray wedge at the circle); subtle |
| `ec.key.extract` | Extract | visible | 102.61 | channel=1, blackPoint=50, whitePoint=200 |
| `ec.key.innerouter` | Inner/Outer Key | no-change | 0.00 | foreground=0, background=1 — needs per-layer foreground/background mattes; none supplied |
| `ec.key.keycleaner` | Key Cleaner | visible | 79.17 | alphaContrast=300, strength=100 — needs keyed alpha first; chained after Keylight (idx 2) it visibly cleans the matte |
| `ec.key.ccsimplewireremoval` | Line Removal | subtle | 1.91 | pointA=[20, 320], pointB=[620, 320], thickness=40 — 10px wire at y=320 is removed; mean diff small because the feature is thin |
| `ec.key.linearcolor` | Linear Color Key | visible | 83.08 | keyColor=[0, 1, 0, 1], tolerance=20, softness=30 |
| `ec.keying.keylight` | Screen Color Key | visible | 94.24 | screenColor=[0, 1, 0, 1], screenGain=150, screenMatte/screenSoftness=20 |
| `ec.key.screen` | Screen Key | visible | 80.03 | screenColor=[0, 1, 0, 1], despill=100, clipBlack=10 |
| `ec.key.unmult` | Unmult | visible | 38.84 | backgroundColor=0, blackLevel=10 |

## Matte (7)

| id | name | status | diff | moved / proof |
|---|---|---|---|---|
| `ec.matte.mattechoker` | Matte Choker | visible | 11.70 | choke1=-56, choke2=83 — matte edges eaten by choke1/choke2 |
| `ec.matte.objectmatte` | Object Matte | subtle | 1.46 | objectMatte/contrast=65, objectMatte/feather=13 — object point+box matte; edges shift slightly (box at defaults) |
| `ec.matte.refinehard` | Refine Hard Matte | visible | 3.18 | decontaminationAmount=35, alphaContrast=430 — matte edge eroded/sharpened; edge-only change |
| `ec.matte.refinesoft` | Refine Soft Matte | subtle | 2.88 | decontamination/decontaminationAmount=35, contrast=65 — soft matte edges shifted; edge-only change |
| `ec.matte.rotobrush` | Roto Brush & Refine Edge | visible | 55.36 | rotoBrushMatte/feather=2 |
| `ec.matte.simplechoker` | Simple Choker | visible | 5.58 | chokeMatte=6.5 — matte shrunk by Choke Matte |
| `ec.obsolete.mochashape` | Tracked Shape Matte | no-change | 0.00 | renderEdgeWidth=True, renderType=2 — obsolete Tracked Shape Matte; needs shapeData from a Mocha shape track (string), none available headless |

## Noise & Grain (13)

| id | name | status | diff | moved / proof |
|---|---|---|---|---|
| `ec.noise.addgrain` | Add Grain | visible | 21.81 | viewingMode=2, previewRegion/showBox=False, tweaking/intensity=2, tweaking/size=2 — intensity is a multiplier (default 1); 50 replaces the frame with… |
| `ec.noise.curlnoise` | Curl Noise | visible | 20.72 | displacementAmount=50, scale=100 |
| `ec.noise.dustscratches` | Dust & Scratches | visible | 3.34 | radius=5, threshold=50 |
| `ec.noise.fractal` | Fractal Noise | visible | 84.24 | contrast=300, transform/scale=50, complexity=10 |
| `ec.noise.matchgrain` | Match Grain | visible | 5.01 | viewingMode=4, previewRegion/showBox=False, noiseSourceLayer=4, tweaking/intensity=50 — needs noiseSourceLayer; matched grain visible at intensity 50 |
| `ec.noise.median` | Median | subtle | 2.32 | radius=3 — radius 3 at 320x180 is a tiny change |
| `ec.noise.medianlegacy` | Median (Legacy) | subtle | 2.32 | radius=3 — radius 3 at 320x180 is a tiny change |
| `ec.noise.noise` | Noise | visible | 28.58 | amount=50 |
| `ec.noise.noisealpha` | Noise Alpha | visible | 8.41 | amount=50, originalAlpha=2 |
| `ec.noise.noisehls` | Noise HLS | visible | 90.52 | hue=100, lightness=50, saturation=50 |
| `ec.noise.noisehlsauto` | Noise HLS Auto | visible | 94.55 | lightness=100, grainSize=10 |
| `ec.noise.removegrain` | Remove Grain | subtle | 1.45 | viewingMode=3, previewRegion/showBox=False, noiseReductionSettings/noiseReduction=3 — viewingMode must be 3 (Final Output); 0 shows the preview regio… |
| `ec.noise.turbulent` | Turbulent Noise | visible | 123.22 | contrast=200, complexity=8 |

## Obsolete (9)

| id | name | status | diff | moved / proof |
|---|---|---|---|---|
| `ec.obsolete.basic3d` | Basic 3D | visible | 58.52 | swivel=45, tilt=30, distanceToImage=200 |
| `ec.obsolete.basictext` | Basic Text | visible | 3.12 | text=Hello, size=80, fillAndStroke/fillColor=[1, 0, 0, 1] |
| `ec.key.colorkey` | Color Key | visible | 5.92 | keyColor=[0, 0, 1, 1], colorTolerance=150 |
| `ec.obsolete.gaussianlegacy` | Gaussian Blur (Legacy) | visible | 12.13 | blurriness=20 |
| `ec.obsolete.lightning` | Lightning | visible | 9.46 | amplitude=30, width=20, segments=12 |
| `ec.key.luma` | Luma Key | visible | 56.23 | keyType=0, threshold=100, tolerance=50 |
| `ec.obsolete.pathtext` | Path Text | visible | 3.14 | text=Hello, character/size=100 |
| `ec.blur.reduceflicker` | Reduce Interlace Flicker | visible | 21.31 | softness=50 |
| `ec.key.spill` | Spill Suppressor | visible | 50.51 | colorToSuppress=[0, 1, 0, 1], suppression=150 |

## Paint (1)

| id | name | status | diff | moved / proof |
|---|---|---|---|---|
| `ec.paint.paint` | Paint | visible | 130.52 | on_transparent=True — one paint.stroke (red V); on_transparent hides the footage so only the stroke is seen |

## Perspective (10)

| id | name | status | diff | moved / proof |
|---|---|---|---|---|
| `ec.perspective.cameratracker` | 3D Camera Tracker | no-change | 0.00 | shotType=0, horizontalAngleOfView=40, showTrackPoints=1, trackPointSize=300 — needs a solved camera (tracker analysis) before it renders anything *0.… |
| `ec.perspective.3dglasses` | 3D Glasses | visible | 67.46 | leftView=4, rightView=4, view3d=2 |
| `ec.perspective.bevelalpha` | Bevel Alpha | visible | 5.48 | edgeThickness=10, lightIntensity=1 |
| `ec.perspective.beveledges` | Bevel Edges | visible | 77.94 | edgeThickness=0.4, lightIntensity=1 |
| `ec.perspective.cccylinder` | Cylinder Wrap | visible | 51.64 | radius=300, rotationY=30 |
| `ec.perspective.dropshadow` | Drop Shadow | visible | 3.83 | opacity=100, distance=20, softness=10 |
| `ec.perspective.ccenvironment` | Environment Map | visible | 94.92 | environment=4, mapping=0 |
| `ec.perspective.radialshadow` | Radial Shadow | visible | 25.61 | lightSource=[0.2, 0.2], projectionDistance=50, opacity=80 |
| `ec.perspective.ccsphere` | Sphere Wrap | visible | 68.18 | radius=200, rotationY=30 |
| `ec.perspective.ccspotlight` | Surface Spotlight | visible | 115.01 | from=[0.2, 0.1], to=[0.5, 0.6], height=100, intensity=200 |

## Simulation (18)

| id | name | status | diff | moved / proof |
|---|---|---|---|---|
| `ec.sim.ccballaction` | Ball Grid | visible | 63.60 | gridSpacing=20, ballSize=150, scatter=50 |
| `ec.sim.ccbubbles` | Bubbles | visible | 44.04 | bubbleAmount=500, bubbleSize=5 |
| `ec.sim.carddance` | Card Dance | visible | 74.53 | rows=15, columns=15, gradientLayer1=4, xPosition/xPosSource=1, xPosition/xPosMultiplier=20 |
| `ec.sim.caustics` | Caustics | visible | 33.49 | water/waterSurface=4, sky/sky=4, water/causticsStrength=1 |
| `ec.sim.foam` | Foam | visible | 67.64 | bubbles/size=1, physics/windSpeed=2 |
| `ec.sim.ccmrmercury` | Liquid Particles | visible | 70.26 | radiusX=100, radiusY=40, velocity=3, birthRate=3 |
| `ec.sim.ccparticlesystems2` | Particle Emitter 2D | visible | 68.21 | particle/particleType=1, birthRate=10, physics/velocity=5 |
| `ec.sim.ccparticleworld` | Particle Emitter 3D | visible | 84.39 | birthRate=5, particle/birthSize=2, particle/maxOpacity=100 |
| `ec.sim.particleplayground` | Particle Playground | visible | 68.22 | cannon/particlesPerSecond=200, cannon/velocity=300 |
| `ec.sim.ccscatterize` | Pixel Scatter | visible | 49.07 | scatter=100 |
| `ec.sim.ccpixelpolly` | Pixel Shatter | visible | 65.47 | force=30, gridSpacing=20 |
| `ec.sim.ccrainfall` | Rainfall | visible | 11.40 | drops=10000, size=3, speed=5000 |
| `ec.sim.shatter` | Shatter | visible | 70.82 | force1/force1Strength=15, shape/repetitions=20, render=1 |
| `ec.sim.ccsnowfall` | Snowfall | visible | 18.50 | flakes=20000, size=5 |
| `ec.sim.ccstarburst` | Starfield | visible | 34.25 | scatter=300, speed=2, size=200, blendWithOriginal=50 |
| `ec.sim.cchair` | Surface Fibers | visible | 76.21 | length=100, density=500 |
| `ec.sim.ccdrizzle` | Water Ripples | visible | 14.54 | dripRate=50, displacement=20 |
| `ec.sim.waveworld` | Wave World | visible | 78.58 | view=1, simulation/gridResolution=100, producer1/producer1Amplitude=2 |

## Stylize (25)

| id | name | status | diff | moved / proof |
|---|---|---|---|---|
| `ec.stylize.ccblockload` | Block Reveal | visible | 14.71 | completion=65, scanlines=False |
| `ec.stylize.brushstrokes` | Brush Strokes | visible | 4.00 | strokeAngle=90, brushSize=4 |
| `ec.stylize.cartoon` | Cartoon | visible | 29.48 | advanced/edgeContrast=0.82, detailRadius=35.3 |
| `ec.stylize.ccthreshold` | Channel Threshold | visible | 40.79 | threshold=210, blend=65 |
| `ec.stylize.coloremboss` | Color Emboss | visible | 31.18 | contrast=360, relief=7.03 |
| `ec.stylize.ccrepetile` | Edge Tile Repeat | visible | 93.23 | expandRight=300, expandLeft=300, tiling=2 |
| `ec.stylize.emboss` | Emboss | visible | 81.29 | contrast=360, relief=7.03 |
| `ec.stylize.ccburnfilm` | Film Burn | visible | 126.73 | burn=65, center=[0.4, 0.42] |
| `ec.stylize.findedges` | Find Edges | visible | 41.39 | blend=65, invert=True |
| `ec.stylize.ccglass` | Glass Relief | visible | 9.73 | lightIntensity=165, height=-47.5 |
| `ec.stylize.glow` | Glow | visible | 80.22 | intensity=3, radius=68.5 |
| `ec.stylize.cchextile` | Hexagonal Tiles | visible | 17.49 | radius=342.5, rotate=90 |
| `ec.stylize.cckaleida` | Kaleidoscope | visible | 74.51 | size=295, rotation=90 |
| `ec.stylize.mosaic` | Mosaic | visible | 21.48 | result |
| `ec.stylize.motiontile` | Motion Tile | visible | 65.77 | tileWidth=165, tileHeight=165 |
| `ec.stylize.ccmrsmoothie` | Palette Map | visible | 90.96 | smoothness=72 |
| `ec.stylize.ccplastic` | Plastic Shading | visible | 27.60 | lightIntensity=165, height=-56.2 |
| `ec.stylize.posterize` | Posterize | visible | 29.41 | level=3 |
| `ec.stylize.ccthresholdrgb` | RGB Threshold | visible | 70.89 | redThreshold=210, greenThreshold=210 |
| `ec.stylize.roughenedges` | Roughen Edges | visible | 4.03 | border=60, scale=60 |
| `ec.stylize.scatter` | Scatter | visible | 65.80 | amount=82.5 |
| `ec.stylize.strobe` | Strobe Light | visible | 97.71 | strobeColor=[0.9, 0.15, 0.15, 1] |
| `ec.stylize.texturize` | Texturize | subtle | 1.36 | textureLayer=52, textureContrast=2, lightDirection=60 — bright relief arc from the Green layer texture (textureLayer 52); gentle, small diff |
| `ec.stylize.threshold` | Threshold | visible | 116.40 | level=45 |
| `ec.stylize.ccvignette` | Vignette | visible | 20.08 | amount=-47.5, center=[0.4, 0.42] |

## Text (2)

| id | name | status | diff | moved / proof |
|---|---|---|---|---|
| `ec.text.numbers` | Numbers | visible | 8.98 | size=142.6, fillAndStroke/strokeWidth=33.2 |
| `ec.text.timecode` | Timecode | visible | 26.52 | textSize=142.6, displayFormat=2 |

## Time (8)

| id | name | status | diff | moved / proof |
|---|---|---|---|---|
| `ec.time.echo` | Echo | visible | 27.44 | echoTime=-0.2, numberOfEchoes=5, decay=0.8 |
| `ec.time.pixelmotionblur` | Pixel Motion Blur | subtle | 0.56 | shutterAngle=720, vectorDetail=80 — shutter blur on the small-pixel clip is faint at half res |
| `ec.time.posterizetime` | Posterize Time | visible | 7.18 | frameRate=2 — at 2 fps the t=1.1 render shows the t=1.0 frame; compared with the plain frame at 1.1 (diff 7.18) |
| `ec.time.ccwidetime` | Temporal Blend | visible | 7.82 | forwardSteps=10, backwardSteps=10 |
| `ec.time.ccforcemotionblur` | Temporal Motion Blur | subtle | 2.10 | motionBlurLevels=32, shutterAngle=720 — motion trails visible in the bars (diff 2.1 at half res) |
| `ec.time.timedifference` | Time Difference | visible | 123.90 | targetLayer=27, timeOffset=-0.5, contrast=100 |
| `ec.time.timedisplacement` | Time Displacement | visible | 7.82 | displacementMapLayer=4, maxDisplacementTime=0.5 |
| `ec.time.timewarp` | Timewarp | visible | 9.24 | speed=25 |

## Transition (17)

| id | name | status | diff | moved / proof |
|---|---|---|---|---|
| `ec.transition.blockdissolve` | Block Dissolve | visible | 64.09 | completion=50, blockWidth=40, blockHeight=40 |
| `ec.transition.cardwipe` | Card Wipe | visible | 90.94 | completion=50, rows=8, columns=8 |
| `ec.transition.ccglasswipe` | Glass Wipe | visible | 64.82 | completion=50, layerToReveal=4, softness=30, displacementAmount=30 |
| `ec.transition.gradientwipe` | Gradient Wipe | visible | 56.11 | completion=50, gradientLayer=4, softness=20 |
| `ec.transition.ccgridwipe` | Grid Wipe | visible | 63.94 | completion=50, tiles=10 — mid-wipe; tiles open from the center |
| `ec.transition.iriswipe` | Iris Wipe | visible | 33.30 | outerRadius=150, feather=10 |
| `ec.transition.cclightwipe` | Light Wipe | visible | 73.57 | completion=50, intensity=200 |
| `ec.transition.cclinesweep` | Line Sweep | visible | 66.05 | completion=50, thickness=100 |
| `ec.transition.linearwipe` | Linear Wipe | visible | 65.31 | completion=50, angle=0, feather=20 |
| `ec.transition.ccimagewipe` | Luminance Image Wipe | visible | 55.85 | completion=50, layer=4, borderSoftness=20 |
| `ec.transition.ccradialscalewipe` | Radial Scale Wipe | visible | 104.08 | completion=50 |
| `ec.transition.radialwipe` | Radial Wipe | visible | 68.52 | completion=50, feather=10 |
| `ec.transition.ccscalewipe` | Scale Wipe | visible | 35.16 | stretch=50 |
| `ec.transition.ccjaws` | Serrated Wipe | visible | 90.77 | completion=50, height=50, width=100 |
| `ec.transition.cctwister` | Twist Wipe | visible | 115.22 | completion=50, backside=4 |
| `ec.transition.venetian` | Venetian Blinds | visible | 65.93 | completion=50, width=30, feather=5 |
| `ec.transition.ccwarpomatic` | Warp Dissolve | visible | 63.25 | completion=50, layerToReveal=4, warpAmount=50 |

## Utility (9)

| id | name | status | diff | moved / proof |
|---|---|---|---|---|
| `ec.utility.applylut` | Apply Color LUT | visible | 33.97 | lut=work/test.cube |
| `ec.utility.cineon` | Cineon Converter | visible | 26.57 | gamma=3.84 |
| `ec.utility.colorprofileconverter` | Color Profile Converter | visible | 13.00 | inputProfile=2, outputProfile=4 |
| `ec.utility.facemeasurements` | Face Measurements | param-only | 0.00 | headScale=130, mouthWidth=130 — no face-track data headless; controls are animatable props, read back with prop.get (mouthOpenness uid/value) |
| `ec.utility.facetrackpoints` | Face Track Points | param-only | 0.00 | leftEyeTop=[0.3, 0.32], leftEyeBottom=[0.3, 0.32] — no face-track data headless; 26 point props read back via prop.get (noseTip [320,192.6]) |
| `ec.utility.growbounds` | Grow Bounds | no-change | 0.00 | result — Grow Bounds only widens the layer's render area; alone it draws nothing (visible only under an effect that exceeds bounds) |
| `ec.utility.hdrcompander` | HDR Compander | visible | 101.18 | gain=65.35, gamma=2.3 |
| `ec.utility.hdrcompression` | HDR Highlight Compression | visible | 17.46 | amount=35 |
| `ec.utility.ccoverbrights` | Out-of-Range Display | visible | 80.79 | highlightColor=[0.9, 0.15, 0.15, 1] |
