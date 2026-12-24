# EffectCraft command catalog — 770 ids

Generated from the 0.27.0 command list (`effectcraft-cli commands`, 770 ids) and the evidence below. Status per id:
**verified** = a read-back (property, saved project field, written file, `editor.state`) changed as expected;
**read-ok** = a get/list returned real data;
**not proved** = the command was accepted but no readable change could be shown (reply-only, or a UI action with no headless reader), or its input could not be set up;
**refused** = the documented parameters were tried and the command refused (exact error in the Evidence column);
**ui-only** = answered `{"frontend": "<id>"}` or needs the viewer, a panel or a dialog.


Evidence is from headless testing of the native binary unless the entry says otherwise; the 4 added ids, the 51 changed ids, the remaining unproved ids and a render regression were checked again on the 0.27.0 Flatpak. The params column is the short form of the command's own parameter doc; run `effectcraft-cli commands --filter <id>` or `command.describe {command:<id>}` for the full text. Counts: verified 579, read-ok 97, not proved 11, refused 32, ui-only 51.

## file (66)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `file.newProject` | verified |  | after it, comp.new/layer commands land in an empty project; saveAs writes a 91 KB .ecproj |
| `file.openDemoProject` | verified |  | in one run + project.summary: demo project with Lower Third (1920x1080 29.97), Background solid, etc., activeComp 517 |
| `file.open` | verified | {path} | returns {path:...copy.ecproj,repaired:[],savedBy:<writer version>} |
| `file.save` | verified | {path?} | returns {bytes, path}; file written … |
| `file.saveAs` | verified | {path} | returns {bytes:91897,path:...}; the file exists |
| `file.incrementAndSave` | verified |  | returns {path:work/t-file 2.ecproj}; the copy exists |
| `file.revert` | verified |  | in one run: prop.set opacity 50, revert returns {path,repaired:[]}, opacity reads 100 |
| `file.import` | verified | {paths: [string] (files or folders), sequence?: bool (the Sequence checkbox: true imports… | items [124] frame.png; PSD importAs composition -> comp 125 + frame Layers folder; .pcraft importAs composition -> comp + layered Layers folder with a warning that saved pixels ar … |
| `file.projectSettings` | verified | {bitDepth?: 8\|16\|32, colorEngine?: adobe\|ocio, workingSpace?: none\|srgb\|rec709\|rec2… | returns settings with bit_depth Bpc16, color_engine Ocio, working_space AcesCg, hdr ToneMap |
| `file.cycleBitDepth` | verified |  | 8 -> "16 bpc" -> "32 bpc" |
| `file.close` | verified | {comp?} | openComps drops Inner |
| `file.closeProject` | verified |  | file.save in the same run afterwards refused: 'no path: use file.saveAs {path}' … |
| `file.saveCopy` | verified | {path} | returns {bytes:95964}; file exists |
| `file.checkOutput` | verified | {path} → {path, blocked, source?: footage\|proxy\|project, reason?}: whether an export ma… | new path: {blocked:false}; footage path: {blocked:true,source:footage,reason:"... is the footage "clip.mp4" of this project, and footage is never written over"} |
| `file.importMultiple` | verified | {paths: [string]} | returns {items:[124,125,126,127]} |
| `file.importPlaceholder` | verified | {name?, width?, height?, frameRate?, duration? (s)} | returns {item:129}; findMissing then reports it |
| `file.importSolid` | verified | {name?, color?, width?, height?} | returns {item:128} |
| `file.newCompFromSelection` | verified | {duration? (s, for stills), single?: bool (one comp for all), dimensionsFrom?: index, seq… | in one run with 2 footage items selected: returns {comps:[132]} |
| `file.collectFiles` | verified | {folder} | returns {copied:0,errors:[],project:.../collected/t-file.ecproj} |
| `file.consolidateFootage` | verified |  | returns {removed:0} |
| `file.removeUnusedFootage` | verified |  | returns {removed:6} |
| `file.reduceProject` | verified | {} (keeps the selected comps and what they use) | in one run with Main selected: returns {removed:1} |
| `file.findMissing` | read-ok | {what: footage\|effects\|fonts} | returns {items:[129]} (the placeholder) |
| `file.runScript` | verified | {path (.jsx/.js JavaScript, or a .jsonl/.json command script) \| name (an installed or sa… | returns {ok:true,output:"comp=Main layers=4 fps=24 dur=3\nfalse",result:"Ctrl / 640x360"}; a .json steps file runs too ({steps:8}) |
| `file.interpretFootage` | verified | {items?\|item?, frameRate?: fps\|"file", alpha?: straight\|premultiplied\|ignore\|guess,… | in one run with the item selected: item metadata frameRate 24 -> 30, alpha Ignore -> Straight … |
| `file.rememberInterpretation` | not proved | {item?} | not exercised: returns null; no readable change in saved project |
| `file.applyInterpretation` | verified | {items?\|item?} | in one run with the other footage selected: returns {items:1} |
| `file.replaceFootage` | verified | {path, item?, sequence?: bool (a numbered still brings its image sequence; default: the i… | in one run with the item selected: returns null; the item becomes logo.svg |
| `file.replaceWithPlaceholder` | verified | {item?, width?, height?, frameRate?, duration?} | in one run with an Image item selected: metadata codec Placeholder, path "", missing true, 50x50, duration 1 |
| `file.replaceWithSolid` | verified | {item?, color?, width?, height?} | in one run with the image selected: summary type Image -> Solid |
| `file.reloadFootage` | verified | {items?\|item?} | in one run with the item selected: returns {reloaded:1} |
| `file.revealInFinder` | verified | {item?} | in one run with the item selected: returns {url:file:///.../work/fix} |
| `file.relinkFootage` | verified | {folder: string (recursive desktop search, no symlinks; max 100000 entries), dryRun?: boo… | returns {job:"task:1",started:true} |
| `file.exportLottie` | verified | {comp?, path (.json or .lottie), includeExpressions?: bool, textAsShapes?: bool} | returns {bytes:1781,warnings:[]}; file exists |
| `file.importLottie` | verified | {path (.json or .lottie)} | returns {comp:430,items:[405,406,430],warnings:[]} |
| `file.importAep` | verified | {path (.aep or .aepx), allowLosses?: bool (import although parts cannot be imported), dry… | dryRun returns the full report; a real import returns {comps:[432,437,438,443,444],folder:431} |
| `file.exportAep` | verified | {path (.aep), allowLosses?: bool (export although parts cannot be exported), dryRun?: boo… | returns {bytes:149638,report:{exported:{...}}}; file exists |
| `file.importProject` | verified | {path (.ecproj or .ecprojx)} — merges the project into a folder named after the file; ret… | returns {folder:179,comps:[Main,Inner],items:[10 ids],missingMedia:[]} |
| `file.importTimeline` | verified | {path (.xml Final Cut Pro XML from Premiere Pro or .fcpxml .otio .edl .aaf .omf), format?… | returns {format:xml,comps:[853],items:[854,855,903],missing:[]} … |
| `file.exportTimeline` | verified | {comp?, path (Final Cut Pro XML .xml for Premiere Pro or .fcpxml .otio .edl .aaf .omf), f… | returns {bytes:7038,clips:3,sequences:1,prerendered:[...mov]}; file exists; otio export also worked |
| `file.timelineFormats` | read-ok |  | returns formats xml/fcpxml/otio/edl/aaf/omf with import/export flags |
| `file.watchFolder` | verified | {folder, stop?: bool} → watches the folder for .ecproj files with queued renders, renders… | returns {watching:...}, rendered [{project,state:done,note:"nothing queued"}]; a job.ecproj.status.json is written |
| `file.watchFolder.poll` | verified | {folder? (default: the watched one)} → renders new projects now: {watching, rendered: [{p… | in one run after watchFolder: returns {rendered:[],watching:...} |
| `file.importVanishingPoint` | refused | {} (always disabled: undocumented format) | error: "Vanishing Point Exchange (.vpe) files can't be imported: the format has no public specification, and EffectCraft only implements documented formats" |
| `file.openRecent` | verified | {index? \| path?} | returns {path:work/t-file.ecproj,...} |
| `file.clearRecent` | verified |  | file.recoveryInfo recentProjects (non-empty) -> [] after file.clearRecent … |
| `file.autoSave` | verified |  | returns {path:work/EffectCraft Auto-Save/t-file auto-save 1.ecproj}; the file exists |
| `file.recoveryInfo` | read-ok |  | returns {folder,lastAutoSave:null,latestOnDisk:...auto-save 1.ecproj,recentProjects:[work/t-file.ecproj]} |
| `file.importRecent` | refused | {index? \| path?} | error: "command `file.importRecent` is not available right now: no recent footage" |
| `file.clearRecentFootage` | refused |  | error: "command `file.clearRecentFootage` is not available right now: no recent footage" |
| `file.saveCopyAsXml` | verified | {path: .ecprojx} | returns {bytes:336546}; file exists |
| `file.replaceWithLayeredComp` | verified | {item?} | in one run with a PSD selected: returns {comp:930}; new comp "frame" + "frame Layers" folder with Blob/Title/BG items |
| `file.replaceWithPrecomp` | verified | {item?} | in one run with the other PSD selected: returns {comp:1003,layer:1004,replaced:0} |
| `file.executeFile` | refused | {path, confirmed?} | error: "scripts can't execute files unless Settings ▸ Scripting & Expressions ▸ Allow Scripts to Write Files and Access Network is on" |
| `file.createProxy` | verified | {kind: still\|movie, comp?\|item?, path?\|output? (template), resolution? (default 0.5)} | returns {comp,item,kind:still,output}; saved render_queue gains a Queued PNG Sequence with Alpha item; the proxy file is not written until rendered … |
| `file.setProxy` | verified | {path, items?\|item?} | in one run with Main selected: returns {items:[1],path,width:320,height:180} |
| `file.setProxyNone` | verified | {items?\|item?} | after project.select + file.setProxy: saved items/1 proxy set -> null … |
| `file.useProxy` | verified | {items?\|item?, on?} | in one run: returns {items:[1],on:true} |
| `file.interpretProxy` | not proved | {items?\|item?, alpha?, guessAlpha?, matteColor?\|premulColor?, invertAlpha?, frameRate?,… | not exercised: refused 'the selected items have no proxy' |
| `file.installScript` | refused | {path (.jsx / .js)} → copies it to the Scripts folder; it appears in File ▸ Scripts | error: "this session has no settings folder to install scripts into" |
| `file.installScriptUIPanel` | refused | {path (.jsx / .js)} → copies it to the ScriptUI Panels folder; it appears in the Window m… | same error: "no settings folder to install scripts into" |
| `file.uninstallScript` | refused | {name (a script at the top of a Scripts folder, not `Folder/File.jsx`)} | error: "no settings folder" |
| `file.scripts.list` | read-ok | {} → [{name (`Folder/File.jsx` in a subfolder), panel, source: installed\|sample\|extensi… | returns sample and extension scripts [{name,panel,source}] |
| `file.runStartupScripts` | verified | {} → runs the scripts in Scripts/Startup in alphabetical order (frontends call it at laun… | returns {ran:[],waiting:[],failed:[]} |
| `file.runShutdownScripts` | verified | {} → closes the project, then runs the scripts in Scripts/Shutdown in alphabetical order… | returns {ran:[],waiting:[],failed:[]} |
| `file.newFromTemplate` | ui-only | {} → the Home screen's Templates tab | returns {"frontend":"file.newFromTemplate"} |

## render (4)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `render.backend` | verified | {backend?: gpu\|cpu} | active: gpu/default -> cpu; renderer "Software Rendering" |
| `render.addOutputModule` | verified | {item?\|index? (default: the last item), format?, output?, channels?, quality?, bitrate?,… | extraOutputs: [] -> [PNG Sequence RGB] |
| `render.preRender` | verified | {comp?, output?: path\|template, format?} | queue items: 1 -> 2 (new item id 2 index 2) |
| `render.saveCurrentPreview` | verified | {comp?, path} | preview_00000..00071.png written, 640x360, 594144 bytes |

## roto (14)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `roto.models` | read-ok |  | built-in classical + sam2 models list, folder path |
| `roto.model.select` | verified | {id: classical\|mobilesam\|sam2.1-hiera-tiny\|sam2.1-hiera-small\|sam2.1-hiera-base-plus\… | select sam2.1-hiera-tiny -> {active:'classical',model:'sam2.1-hiera-tiny'}; roto.models now shows sam2.1-hiera-tiny selected:true (active classical since model not installed); old … |
| `roto.model.install` | refused | {path: weights file, id?, wait?} — verified against the registry's SHA-256 | "this is not the published MobileSAM file (size or SHA-256 differs)" |
| `roto.model.download` | refused | {id, wait?} — the official weights, verified (desktop; uses the system curl) | not run: downloads official weights (no-download rule) |
| `roto.model.remove` | refused | {id} | "unknown model `classical` (see roto.models)" |
| `roto.stroke` | verified | {layer?, kind?: fg\|bg\|refine\|refineErase, points: [[x, y], …] (layer pixels), frame? (… | reply {effect:83, strokes:1, span:[0,20], kind:'fg'}; Roto Brush effect added to clip … |
| `roto.propagate` | verified | {layer?, effect?, direction?: forward\|backward\|both, to? (layer frame: extend the span)… | status computed [0..20] |
| `roto.span` | verified | {layer?, effect?, start?, end? (layer frames)} | after roto.stroke: roto.status span [0,20] -> [0,48] … |
| `roto.freeze` | verified | {layer?, effect?, wait?} | after roto.stroke: roto.status frozen false -> true (frames 0..20, 21 frames) … |
| `roto.unfreeze` | verified | {layer?, effect?} | after freeze: roto.status frozen true -> false … |
| `roto.clearStrokes` | verified | {layer?, effect?, frame? (only this layer frame), kind?, object? (only this object's stro… | after roto.stroke: reply {removed:1, strokes:0}; roto.status strokes 1 -> 0 … |
| `roto.cancel` | verified |  | precondition: propagate wait:false ran first; {"stopped":true} |
| `roto.options` | verified | {diameter?, refineDiameter?, view?: alphaBoundary\|alpha\|alphaOverlay\|none, overlayColo… | diameter 10 -> 30, view alpha |
| `roto.status` | read-ok | {layer?, effect?, frame? (layer frame: also report its matte), matte?: include the matte… | compute:true returns area 10491, centroid [160.42,67.25], computed [0..10] … |

## face (5)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `face.models` | read-ok |  | classical + mediapipe-face entries, folder path |
| `face.model.select` | verified | {id: classical\|mediapipe-face, wait?} (face tracking uses it; wait: loaded before return… | select mediapipe-face -> model recorded; face.models shows mediapipe-face selected:true, active classical (not installed); bogus refused |
| `face.model.install` | refused | {path: model file, id?, wait?} — verified against the registry's SHA-256 | "this is not the published MediaPipe Face Landmarker file (size or SHA-256 differs)" |
| `face.model.download` | refused | {id, wait?} — the official model, verified (desktop; uses the system curl) | not run: downloads the official model (no-download rule) |
| `face.model.remove` | refused | {id} | "unknown model `classical` (see face.models)" |

## library (8)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `library.list` | read-ok | {query?, tag?, installed?: bool} → {catalog, fetched, packages: [{id, name, author, descr… | {available:true,packages:[],folder:"<home>/.config/effectcraft/Plug-ins/Library"} |
| `library.missing` | read-ok | {} → {effects: [{effect, packages: [package id]}]} — effects the project uses that aren't… | {effects:[]} |
| `library.refresh` | verified | {catalog?: https:// or file:// URL of an index.json (default: the community catalog; file… | valid local index.json -> {packages:0}; missing catalog refused 'cannot read .../missing.json: No such file or directory' … |
| `library.preview` | refused | {id, version?, wait?} → {id, version, width, height, fps, frames, changes, animated, effe… | not run: downloads a release asset (no-download rule) |
| `library.install` | refused | {id, version?, wait?} — downloads the release (a GitHub release asset, in the package's r… | not run: downloads a GitHub release asset (no-download rule) |
| `library.update` | refused | {id? (default: every package with an update), wait?} | not run: downloads release assets (no-download rule) |
| `library.uninstall` | refused | {id} — its effects stay registered until the next start | not run: catalog/install state absent headless |
| `library.loadInstalled` | read-ok | {} → {loaded, errors} (the app runs it at start-up) | {loaded:[],errors:[]} |

## edit (27)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `edit.undo` | verified | {steps?: how many (default 1; stops early when the history runs out, the answer counts th… | prop.set opacity 40, then undo -> {undone:"Change Property"}, value back to 100 … |
| `edit.redo` | verified | {steps?: how many (default 1; stops early when nothing is left to redo, the answer counts… | after undo: {redone:...}, value 100 -> 40 … |
| `edit.cut` | verified | {layers?} (layers in selection order; keyframes, effects or shape items when they are sel… | returns 1; in one run with edit.paste the layer comes back as [228] … |
| `edit.copy` | verified | {layers?} (layers in selection order; keyframes, effects or shape items when they are sel… | returns 1; paste creates "Blob 2" … |
| `edit.copyWithPropertyLinks` | verified | {layers?} (selected properties, or layers, as expressions linking to the originals) | returns {layers:1}; pasted copy's position expression = comp("Main").layer("Blob").transform("Position") |
| `edit.copyWithRelativePropertyLinks` | verified | {layers?} (like Copy with Property Links, using thisComp) | pasted copy's expression = thisComp.layer("Blob").transform("Position") |
| `edit.copyExpressionOnly` | verified |  | returns {expressions:1} with a property selected |
| `edit.paste` | verified | {} (layers above the topmost selected layer, in copy order; keyframes at the CTI, effects… | returns a new layer id or {expressions:1}; text paste returned {text:"Jane"} … |
| `edit.pasteSvg` | verified | {svg: SVG markup, name?, comp?} → {layer, skipped} (Edit ▸ Paste runs it for SVG on the s… | returns {layer:406,skipped:[]} |
| `edit.pasteReversedKeyframes` | verified | {layers?, prop?\|path?, time?} | returns 3; copied values [0,300,600] land as [600,300,0] at times 0,1,2 |
| `edit.clear` | verified | {layers?} | returns 1; position keys 3 -> 0 |
| `edit.duplicate` | verified | {layers?, merge?} (without layers: during a text edit the edited layer, else the selected… | returns [124]; "Title 2" appears in the stack |
| `edit.splitLayer` | verified | {layers?} | at CTI 1.5: returns [164]; Title becomes two layers 0-1.5 and 1.5-3 |
| `edit.liftWorkArea` | verified | {layers?} | work area 0.5-2: Blob split into 0-0.5 and 2-3 (gap kept) |
| `edit.extractWorkArea` | verified | {layers?} | work area 0.5-2: segments 0-0.5 and 0.5-1.5 (gap closed) |
| `edit.selectAll` | verified |  | returns 4 (all layers) |
| `edit.deselectAll` | verified |  | editor.state.selected_layers [27] -> [] … |
| `edit.label` | verified | {label: Red\|Yellow\|Aqua\|…, layers?, keys?, target?: layers} | comp.info label Red -> Yellow |
| `edit.selectLabelGroup` | verified |  | in one run with layer.select Title: returns {layers:2} (the Yellow layers) |
| `edit.purgeUndo` | verified |  | prop.set then edit.purgeUndo in one run; edit.undo refused: 'not available right now: nothing to undo' … |
| `edit.purge` | verified | {what?: all\|memoryAndDisk\|memory\|disk\|3d\|image\|snapshot, wait?: bool (until deleted… | returns {purged:"memory",diskEntries:0} … |
| `edit.editOriginal` | verified |  | in one run with a footage layer selected: returns {url:file:///.../frame.png} |
| `edit.history.list` | read-ok | {} → {states: [{index, id, label, parent, depth, current, line, future}], current, branch… | returns {states:[{index,id,label,current,line,future,parent}],current,branches} |
| `edit.history.goto` | verified | {index? (from edit.history.list) \| id? \| steps? (negative = back along the line), expec… | returns {current:1,label:Change Property}; opacity 60 -> 30 … |
| `edit.pasteTextMatchFormatting` | verified | {text?} (the clipboard's text in the style at the caret) | in one run after copying text: Title 2 sourceText -> "Copied" |
| `edit.pasteTextFormattingOnly` | not proved | {layer?} (the copied text's formatting on the selected text or text layers) | not exercised: still refused 'copy some text first' (no clipboard text headless) |
| `edit.history` | verified | {steps?: n (undo n steps), redo?: n, expect?: state id (refused when it is not the curren… | returns {undo:[],redo:[Change Property]}; opacity 50 -> 30 … |

## cache (1)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `cache.diskStats` | read-ok |  | {"enabled":false} |

## comp (33)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `comp.new` | verified | {name?, width?, height?, frameRate?, duration? (s), startTime? (s) \| startTimecode?, bac… | info project.items: Main comp 640x360 24fps dur 3 appears |
| `comp.settings` | verified | {comp?, name?, width?, height?, anchor? 0-8 (resize anchor, 4 = center), frameRate?, dura… | items.1.kind.background: [0,0,0] -> [0.0627,0.0627,0.0784] |
| `comp.setPosterTime` | verified |  | items.1.kind.poster_time: 0 -> 317520000000 ticks (1.25 s, CTI set first with time.set) |
| `comp.trimToWorkArea` | verified | {comp?} | kind.duration 3 s -> 2 s, work_area [0.5,2.5] -> [0,2] |
| `comp.open` | verified | {comp: id\|name} | info activeComp: 123 -> 1 |
| `comp.close` | verified | {comp?} | openComps: [1,123] -> [1] |
| `comp.workArea` | verified | {start?, end?, set?: begin\|end (at CTI)} | kind.work_area: [0,3] -> [0.5,2.5] |
| `comp.setSwitch` | verified | {switch: hideShy\|motionBlur\|frameBlending\|draft3d, value?} | kind.hide_shy: false -> true |
| `comp.addMarker` | verified | {time?, comment?} | kind.markers: [] -> [{time:254016000000, comment:M1}] … |
| `comp.deleteAllMarkers` | verified | {comp?} | kind.markers: 1 marker -> [] |
| `comp.renderer` | verified | {renderer?: advanced3d\|classic3d (omit to read), value?} | returns renderer advanced3d; kind.renderer "Classic3D" -> "Advanced3D" |
| `comp.workAreaToSelection` | verified | {comp?, layers? (default the selected layers; the whole composition with none)} | work_area [0,3] -> [1,2] after layer.timing in=1 out=2 |
| `comp.activateRecent` | not proved | {comp?} | not exercised: returns null; no readable recent-comp list in headless mode |
| `comp.info` | read-ok | {comp?} | returns background/duration/frameRate/size/layers with switches |
| `comp.revealInProject` | verified | {comp?} | editor.state.project_selection [] -> [123] … |
| `comp.cropToRegionOfInterest` | refused | {comp?} | error: "command `comp.cropToRegionOfInterest` is not available right now: draw a region of interest in the viewer first" |
| `comp.cropToLayerBounds` | verified | {layers?} | comp 640x360 -> 160x160, offset [80,100] returned |
| `comp.scale` | verified | {comp?, factor? (2 = twice the size) \| width? \| height? (the other side keeps the aspec… | kind width/height 640x360 -> 1280x720 |
| `comp.saveFrameAs` | verified | {path (.png; with queue: an output path or template), time?, scale?, queue?: bool (add a… | file exists: PNG 320x180; returns {width:320,height:180,time:1} |
| `comp.copyFrame` | not proved | {comp?, time?, scale?} | returns {width:640,height:360,time:1.0}; frame still not pasted: edit.paste says 'clipboard is empty' |
| `comp.savePreset` | verified | {name, width, height, pixelAspect, frameRate} (replaces a saved preset with the same name) | comp.presets in the same run lists [{name:Tpl 640,width:640,height:360,frameRate:24,pixelAspect:1}] (per-process; not saved to the project) … |
| `comp.deletePreset` | refused | {name} | error: "invalid parameters for `comp.deletePreset`: no saved preset named `Tpl 640`" |
| `comp.presets` | read-ok |  | returns [] (no presets) |
| `comp.responsiveTime` | read-ok | {op: intro\|outro\|workArea} | intro -> {start:0,end:1}, outro -> {start:1,end:3}, workArea -> {start:0,end:3} at CTI 1 s; nothing persisted … |
| `comp.saveFrameAsPsd` | verified | {path (.psd), comp?, time?, scale?} → a layered PSD: one layer per visible comp layer (bl… | frame.psd exists (Adobe Photoshop Image 640x360 RGBA); returns layers:3 |
| `comp.saveFrameAsExr` | verified | {path (.exr), comp?, time?, scale?} → a multi-layer OpenEXR: composite R,G,B,A + `<layer>… | frame.exr exists (OpenEXR scanline zip); channels include R,G,B,A,Blob.R...,Title.R...,BG.R... |
| `comp.vr.environments` | read-ok | {} → [{output, name, cubeMap, faces: [{face, comp, camera}], view: [x, y, z]}] | after createEnvironment: one env {output:633,cubeMap:482,faces 6 with camera+comp} |
| `comp.vr.setView` | verified | {comp? (an environment's output / cube map / face comp), orientation?: [x, y, z] degrees,… | environments view [-0,0,-0] -> [0,90,0] |
| `comp.flowchart` | ui-only |  | returns {"frontend":"comp.flowchart"} |
| `comp.miniFlowchart` | ui-only |  | returns {"frontend":"comp.miniFlowchart"} |
| `comp.vr.createEnvironment` | verified | {comp?, size?: face pixels (1024), position?: [x,y,z]} | returns {output:633,cubeMap:482,faces:[134,192,250,308,366,424]}; comp.vr.environments lists it |
| `comp.vr.extractCubemap` | verified | {comp?, faceSize?} | returns {cubeMap:668,faceSize:256,layer:669} |
| `comp.openInEssentialGraphics` | verified | {comp?} → makes it the Essential Graphics panel's Primary composition and shows the panel | returns {comp:1,name:Main}; editor.state.essential_primary null -> 1 … |

## layer (126)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `layer.newText` | verified | {text?, name? (layer name; default the text, which the name then follows; a given name st… | layer 124 created, type Text; prop.get text/sourceText = "Example Corp" |
| `layer.newSolid` | verified | {name?, color? #hex\|[r,g,b], width?, height?, pixelAspect?} | layer 164 created with source {type Solid, item 163} |
| `layer.newNull` | verified | {name?} | layer 187 in comp.info, type Null |
| `layer.newShape` | verified | {kind?: rect\|rounded\|ellipse\|star\|polygon\|none, name?, size?, fill?, fillType?, fill… | layer 199 created, type Shape |
| `layer.newAdjustment` | verified | {name?} | comp.info Adjust switches.adjustment true |
| `layer.settings` | verified | {layer?, name? (an empty name makes a text layer's name follow its text again), color?, w… | props Main Subtitle resolves; name Sub -> Subtitle |
| `layer.addItem` | verified | {item: id\|name, time? (s, where the layer starts), index? (1-based stack position; defau… | layer 125 created, type Footage, in 0 out 3 |
| `layer.replaceSource` | verified | {comp?, layers?, layer?, item?: id\|name (default the Project panel selection), fixExpres… | layer 125 source item 124 -> 231 |
| `layer.select` | verified | {layers: [id\|@id\|name\|#n] (kept in this order: the selection is ordered, and add or to… | returns [27] … |
| `layer.selectNext` | verified | {add?} | returns 251 (next layer up) |
| `layer.selectPrevious` | verified | {add?} | returns 4 (previous layer) |
| `layer.extendSelectionNext` | verified |  | returns 251 |
| `layer.extendSelectionPrevious` | verified |  | returns 4 |
| `layer.setSwitch` | verified | {layers?, switch: video\|audio\|solo\|lock\|shy\|collapse\|quality\|fx\|frameBlend\|motio… | comp.info switches.guide false -> true (solo also true after its run) |
| `layer.rename` | verified | {layer?, name} — a text layer's name follows its text until renamed; an empty name follow… | comp.info name Panel -> Card Shape |
| `layer.setComment` | verified | {layers?, comment} | items.1.kind.layers Title comment "" -> "hero text" |
| `layer.setBlendMode` | verified | {layers?, mode?: Normal\|Multiply\|Screen\|…, step?: ±1} | comp.info blendMode Normal -> Screen |
| `layer.setTrackMatte` | verified | {layers? \| layer?, matte: layer\|null, kind?: alpha\|alphaInverted\|luma\|lumaInverted\|… | comp.info trackMatte null -> {kind:"Luma Matte", layer:66} |
| `layer.setParent` | verified | {layers?, parent: layer\|null, compensate?: bool} | comp.info parent null -> 111 |
| `layer.timing` | verified | {layers?, op?: moveInToTime\|moveOutToTime\|moveInToStart\|moveOutToEnd\|trimInToTime\|tr… | at CTI 1 s: in 0 -> 1, out 3 -> 4 (whole layer moves) |
| `layer.moveInToStart` | verified | {layers?} | in -0.5 -> 0 |
| `layer.moveOutToEnd` | verified | {layers?} | in 0.5 -> 1.4583, out 2.0417 -> 3.0 |
| `layer.moveEarlier` | verified | {layers?} | in 0 -> -0.04167 (one frame) |
| `layer.moveLater` | verified | {layers?} | in -0.04167 -> 0 |
| `layer.moveEarlier10` | verified | {layers?} | in 0 -> -0.4167 (10 frames) |
| `layer.moveLater10` | verified | {layers?} | in -0.4167 -> 0 |
| `layer.slip` | verified | {layers?, delta? (seconds) \| frames?, merge?} → {requested, slipped: [{layer, delta, cla… | after trimming in and out: clamped false; render-frame at 1 s differs from the unslipped layer (md5 5c4b1a.. vs 8a7582..) |
| `layer.slipBack` | verified | {layers?} | clamped false; frame at 1 s differs (a201cd..) |
| `layer.slipForward` | verified | {layers?} | clamped false; frame at 1 s differs (d525e1..) |
| `layer.arrange` | verified | {layers?, to: front\|forward\|backward\|back, index?, above?: layer} | comp.info BG index 4 -> 1 |
| `layer.precompose` | verified | {layers?, name?, mode?: move\|leave, adjustDuration?, open?} | new comp 124, layer 125 |
| `layer.unprecompose` | verified | {layer?, force?, dryRun?} → {layers, warnings}: expands the selected pre-comp layer into… | returns {layers:[150,196],warnings:[]} |
| `layer.addMask` | verified | {layer?, shape?: rect\|ellipse\|rounded\|polygon\|star, rect? [x,y,w,h] (layer space; a p… | mask 124 created; prop.get masks/#1/path vertices [[100,120],[300,120],[300,200],[100,200]] … |
| `layer.setMask` | verified | {layer?, mask: index\|uid\|@uid\|name, mode?, inverted?} | mask kind.mode Add -> Subtract, inverted false -> true … |
| `layer.addShapeItem` | verified | {layer?, kind: group\|rect\|ellipse\|star\|polygon\|path\|fill\|stroke\|gfill\|gstroke\|t… | uid 124 path contents/star; trim uid 134; repeater uid 146 … |
| `layer.setText` | verified | {layer?, selected? (every selected, unlocked text layer, none if no layer qualifies; if `… | prop.get text/sourceText "Jane Doe" -> "Example Corp" … |
| `layer.transform` | verified | {layer?, layers?, op: reset\|center\|fit\|fitWidth\|fitHeight\|flipH\|flipV\|offsetPositi… | after setTransform: reset 100/0/100; center same; fit scale [227.6,759.9]; fitWidth [227.6,227.6]; fitHeight [759.9,759.9]; flipH x -759.9; flipV y -759.9 … |
| `layer.style.convertToEditable` | refused | {layers?} | error: "no Photoshop layer styles to convert" |
| `layer.style.showAll` | verified | {layers?} | re-added all 9 styles (dropShadow 241, innerShadow 252, ...) |
| `layer.style.removeAll` | verified | {layers?} | style.list styles -> [] |
| `layer.style.dropShadow` | verified | {layers?} | returns style uid 136; style.list styles[dropShadow, enabled true] |
| `layer.style.innerShadow` | verified | {layers?} | style uid 160 in style.list |
| `layer.style.outerGlow` | verified | {layers?} | style uid 147 in style.list |
| `layer.style.innerGlow` | verified | {layers?} | style uid 170 |
| `layer.style.bevelEmboss` | verified | {layers?} | style uid 184 |
| `layer.style.satin` | verified | {layers?} | style uid 200 |
| `layer.style.colorOverlay` | verified | {layers?} | style uid 208 |
| `layer.style.gradientOverlay` | verified | {layers?} | style uid 212 |
| `layer.style.stroke` | verified | {layers?} | style uid 223 |
| `layer.style.add` | verified | {style: dropShadow\|innerShadow\|outerGlow\|innerGlow\|bevelEmboss\|satin\|colorOverlay\|… | style uid 147; style.list shows it |
| `layer.style.remove` | verified | {layer?, style: id\|name\|uid\|layerStyles} | satin dropped from style.list |
| `layer.style.toggle` | verified | {layer?, style: id\|name\|uid\|layerStyles, value?} | returns false; group toggle layerStyles false |
| `layer.style.globalLight` | verified | {comp?, angle? (deg), altitude? (deg, 0..90), time? (s)} — no values returns the current… | read {angle:120,altitude:30}; set -> {angle:135,altitude:45} |
| `layer.style.list` | read-ok | {layer?} | returns available 9 styles, enabled, group, styles[] |
| `layer.autoOrient` | verified | {mode: off\|alongPath\|towardsCamera\|towardsPointOfInterest, layers?} | items.1.kind.layers Title auto_orient "Off" -> "AlongPath" |
| `layer.newLight` | verified | {kind?: Parallel\|Spot\|Point\|Ambient\|Environment (default Spot; Environment lights and… | layer 313 "Light 1" type Light |
| `layer.newCamera` | verified | {name?, type?: oneNode\|twoNode (default twoNode), preset?: 15mm\|20mm\|24mm\|28mm\|35mm\… | layer 339 "Camera 1" type Camera |
| `layer.cameraSettings` | verified | {layer?, name?, type?, preset?, zoom?, focalLength?, angleOfView?, dof?, focusDistance?,… | props cameraOptions/zoom 888.9 after 50mm |
| `layer.resetCameraPose` | verified | {layer?, comp?, time?: seconds, frame?}: resets camera position, point of interest, orien… | camera.orbit yaw20 pitch10 -> position [589.46,318.92,-740.33]; resetCameraPose layer Camera time 1 -> position [320,180,-888.89], poi [320,180,0] |
| `layer.lightSettings` | verified | {layer?, name?, kind?: Parallel\|Spot\|Point\|Ambient\|Environment (changing to Environme… | props lightOptions/intensity 100 -> 75 |
| `layer.newModel` | verified | {item?: id or name of a 3D model footage item, path?: a .gltf, .glb, .obj, .stl or .fbx f… | item 193, layer 194 (advanced3d true) |
| `layer.new3dPrimitive` | verified | {kind: cube\|sphere\|plane\|torus\|cone\|cylinder, name?, width?, height?, depth?, radius… | layer 455, kind Cube |
| `layer.newPrimitive` | verified | {kind: cube\|sphere\|plane\|torus\|cone\|cylinder, name?, width?, height?, depth?, radius… | layer 494, kind Sphere |
| `layer.environment` | verified | {layers?, on?} | returns {environment:true,layers:[27]}; layer became threeD |
| `layer.addTextAnimator` | verified | {layer?, properties: [anchor\|position\|scale\|skew\|rotation\|opacity\|transformAll\|lin… | animator 124 |
| `layer.addTextAnimatorProperty` | verified | {layer?, animator?: uid\|index (1-based; a uid match wins over an index), property: (see… | animator 124, index 3 |
| `layer.addTextSelector` | verified | {layer?, animator?: uid\|index (1-based; a uid match wins over an index), kind: range\|wi… | animator 124, selector 144 |
| `layer.enablePerChar3D` | verified | {layer?, enabled?: bool, toggle?: bool} | returns {perChar3d:true} |
| `layer.applyTextPreset` | verified | {layer?, preset: typewriter\|fadeUpCharacters\|bounceInWords\|trackingIn\|scramble\|blurI… | animator 160 created |
| `layer.timeStretch` | verified | {layers?, percent?\|duration? (s), hold?: in\|current\|out, op?: reverse} | stretch 100 -> 200, out 3 -> 4.5417 |
| `layer.stretchInToTime` | verified | {layers?} | at CTI 1: in 0 -> 1, out 3 stays, stretch 100 -> 66.67 |
| `layer.stretchOutToTime` | verified | {layers?} | at CTI 2: out 3 -> 2, stretch 66.67 -> 33.33 |
| `layer.timeReverse` | verified | {layers?} | stretch 200 -> -200, start 0.458 -> 5.5 |
| `layer.enableTimeRemap` | verified | {layers?, value?} | props shows timeRemap scalar with 2 keys [0->0, 3->3] |
| `layer.freezeFrame` | verified | {layers?} | time remap keys: 2 keys -> single key at the CTI (1.5) |
| `layer.freezeOnLastFrame` | verified | {layers?} | timeRemap key 2: compTime 3.0 -> 2.9583 and out interpolation Linear -> Hold; prop.get value at t=3.0: 3.0 -> 2.9583 (2.98 also 2.9583) … |
| `layer.updateMarkersFromSource` | read-ok | {layers?} | returns {added:0} |
| `layer.mask.motionBlur` | verified | {layer?, mask?, mode: sameAsLayer\|on\|off} | kind.motion_blur "Off" -> "On" |
| `layer.mask.featherFalloff` | verified | {layer?, mask?, mode: smooth\|linear} | kind.feather_falloff "Smooth" -> "Linear" |
| `layer.mask.hideLocked` | verified | {value?} | returns true |
| `layer.channels` | read-ok | {layer?} → {channels: [name], layers: [{name, rgba: [r, g, b, a channel]}]} — a multi-lay… | channels R,G,B,A,BG.*,Blob.*,Title.*; layers[] with rgba channel names |
| `layer.mask.selectNext` | verified | {layer?} | returns {index:1,layer:27,mask:124} |
| `layer.mask.selectPrevious` | verified | {layer?} | returns {index:1,layer:27,mask:124} |
| `layer.castsShadows` | verified | {layers?, value?} | props materialOptions/castsShadows 0 (Off) -> 1 (On) |
| `layer.tree` | verified | {layer?, comp?, depth?, time? (comp s)} → nodes with `path` | returns the layer's property tree with nodes and paths |
| `layer.quality` | verified | {layers?, quality: best\|draft\|wireframe} | comp.info switches.quality Best -> Draft |
| `layer.sampling` | verified | {layers?, sampling: bilinear\|bicubic, toggle?} | switches.sampling bilinear -> bicubic |
| `layer.frameBlending` | verified | {layers?, mode: off\|frameMix\|pixelMotion} | switches.frame_blend Off -> FrameMix |
| `layer.hideOtherVideo` | verified | {layers?} | saved switches.video: Title true, Ctrl/Blob/BG true -> false … |
| `layer.showAllVideo` | verified | {comp?} | after layer.hideOtherVideo (other videos false): saved switches.video all true again … |
| `layer.unlockAll` | verified | {comp?} | after layer.setSwitch locked=true on Title: saved switches.locked all false … |
| `layer.expressions` | read-ok | {layers?, enabled: bool} | returns {expressions:0} (count enabled) |
| `layer.setTransform` | verified | {layers?, prop: anchor\|position\|scale\|orientation\|rotation\|opacity, value} | props: position [320,180] -> [100,200]; scale 50; rotation 15; opacity 40 |
| `layer.centerAnchor` | verified | {layers?} | Title (text): saved anchor [0,0] -> [0,-22.875] and position y 180 -> 157.125; Blob anchor stays [0,0] (content already centerd) … |
| `layer.quickSetAnchor` | verified | {point: topLeft\|top\|topRight\|left\|center\|right\|bottomLeft\|bottom\|bottomRight, lay… | anchor [0,0] -> [-80,-80], position compensated [160,180] -> [80,100] |
| `layer.mask.shape` | verified | {comp?, layer?, mask?, bounds?: [left, top, right, bottom], rect?: [x, y, w, h], shape?:… | vertices became the ellipse diamond [[100,50],[150,100],[100,150],[50,100]] … |
| `layer.mask.bounds` | verified | {comp?, layer?, mask?} → {comp, layer, mask, left, top, right, bottom}: the mask path's b… | mask 237 bounds = {left:100,top:60,right:540,bottom:300}; after ellipse rect 100,60,200,160 -> {100,60,300,220} |
| `layer.mask.set` | verified | {layer?, mask?, field: feather\|opacity\|expansion, value} | props feather [0,0] -> [12,12]; opacity 50; expansion 3 |
| `layer.mask.reset` | verified | {layer?, mask?} | feather 12, opacity 50, expansion 3 -> 0/100/0 |
| `layer.mask.remove` | verified | {layer?, mask?} | returns {removed:1}; masks 1 -> 0 |
| `layer.mask.removeAll` | verified | {layers?} | returns {removed:1}; masks -> 0 |
| `layer.mask.mode` | verified | {layer?, mask?, mode: None\|Add\|Subtract\|Intersect\|Lighten\|Darken\|Difference} | mask kind.mode -> Intersect |
| `layer.mask.invert` | verified | {layer?, mask?, value?} | kind.inverted false -> true |
| `layer.mask.lock` | verified | {layer?, mask?, value?} | kind.locked -> true (unlockAll/lockOthers run after) |
| `layer.mask.unlockAll` | verified | {layers?} | paired with layer.mask.lock: saved Mask 1 kind.locked true -> false … |
| `layer.mask.lockOthers` | verified | {layer?, mask?} | after locking Mask 1 on a 2-mask layer: saved Mask 1 locked false, Mask 2 locked true … |
| `layer.addMarker` | verified | {layers?, time?, comment?} | saved layer markers [] -> [{time:254016000000,comment:LM1}] |
| `layer.markersLock` | verified | {layers?, value?} | returns true; deleteAllMarkers then did nothing (marker kept) until unlocked |
| `layer.deleteAllMarkers` | verified | {layers?} | layer markers -> [] once markersLock false |
| `layer.trackMatte` | verified | {layers?, op: none\|alpha\|alphaInverted\|luma\|lumaInverted\|above\|below} | comp.info trackMatte null -> {kind:"Alpha Matte",layer:150} |
| `layer.openSource` | ui-only | {layer?} | returns {"frontend":"window.panel"} |
| `layer.revealInFinder` | not proved | {layer?} | returns file URL for still.png's media folder; no file manager headless so not seen |
| `layer.revealSource` | verified | {layers?} | returns {item:3,items:[3]}; editor.state.project_selection [] -> [3] … |
| `layer.revealExpressionErrors` | read-ok | {comp?} | returns {errors:[]} |
| `layer.sequence` | verified | {layers? (in order), overlap?: bool, duration? (s), transition?: off\|dissolveFront\|cros… | saved layers: Title 0-3 s, Blob in 0->3 s out 3->6 s, BG 6->9 s (in/out/start staggered in order); duration 0.5 still ignored on 3 s layers … |
| `layer.create` | verified | {op: editableText\|shapesFromText\|masksFromText\|shapesFromVector\|instance3d, layers?} | new Shape layer 124 named "Title Outlines"; masksFromText made layer 372 |
| `layer.quickOffset` | verified | {delta (comp s: the last layer's move), layers? (in order; default the selection), merge?… | returns offsets [{Title,0},{Blob,1}]; Blob in 0 -> 1, Title stays 0 |
| `layer.style.options` | ui-only | {layer?, style?: blendingOptions\|dropShadow\|…} | returns {"frontend":"layer.style.options"} |
| `layer.openLayer` | ui-only | {layer?} | returns {"frontend":"layer.openLayer"} |
| `layer.autoTrace` | verified | {layer?, timeSpan?: currentFrame\|workArea, channel?: alpha\|red\|green\|blue\|luminance,… | returns {frames:1,masks:1} |
| `layer.sceneEditDetection` | verified | {layer?, mode?: markers\|split\|splitPrecompose, threshold? (0…1, 0.25), wait?: bool} | wait:true returns {cuts:[], layers:[29]} and jobs.list shows finished task:1 kind sceneDetect status done with that result (no cuts in the synthetic clip) … |
| `layer.alignVideoToData` | verified | {layer?, data?: data footage id\|name, key?: time field, videoStart?: ISO date-time \| hh… | returns {samples:3,shift:9694,startTime:9694} |
| `layer.nudge` | verified | {x?, y? (comp pixels), layers?, merge?} | returns {moved:[27]} |
| `layer.align` | verified | {edge: left\|hcenter\|right\|top\|vcenter\|bottom, to?: composition\|selection (default c… | returns {moved:[27,66]} |
| `layer.distribute` | verified | {mode: left\|hcenter\|right\|top\|vcenter\|bottom (edges or centers), layers?} | returns {moved:[66]} |
| `layer.newContentAwareFill` | verified | {layer?, method?: object\|surface\|edgeBlend, range?: workArea\|entire, alphaExpansion? (… | wrote work/Fill/clip_mp4_Fill_1/fill_00000.png ... |

## view (79)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `view.set3DView` | verified | {view: activeCamera\|default\|front\|left\|top\|back\|right\|bottom\|custom1\|custom2\|cu… | get3D view -> front … |
| `view.setPaneView` | verified | {pane?: 0 (the active pane) \| 1 \| 2 \| 3 (= position pane - 1), position?: 0..3 (top-le… | views [activeCamera,top,front,right] … |
| `view.activatePane` | verified | {position: 0..3 (a pane the view layout shows: top-left, top-right, bottom-left, bottom-r… | views:4 activatePane position 1 -> {position:1,view:'front'}; get3D activePosition 1, label Front; position 9 refused |
| `view.3d.activeCamera` | verified | {comp?} | get3D view -> activeCamera |
| `view.3d.default` | verified | {comp?} | get3D view -> default |
| `view.3d.front` | verified | {comp?} | get3D view -> front |
| `view.3d.left` | verified | {comp?} | get3D view -> left |
| `view.3d.top` | verified | {comp?} | get3D view -> top |
| `view.3d.back` | verified | {comp?} | get3D view -> back |
| `view.3d.right` | verified | {comp?} | get3D view -> right |
| `view.3d.bottom` | verified | {comp?} | get3D view -> bottom |
| `view.3d.custom1` | verified | {comp?} | get3D view -> custom1 |
| `view.3d.custom2` | verified | {comp?} | get3D view -> custom2 |
| `view.3d.custom3` | verified | {comp?} | get3D view -> custom3 |
| `view.3d.last` | verified | {comp?} | after front,top: last returns front; view.get3D -> front |
| `view.lookAtSelected` | verified | {comp?, layers?} | camera poi/position returned |
| `view.lookAtAll` | verified | {comp?} | poi/position returned |
| `view.reset3DView` | verified | {comp?} | view.get3D camera eye [0,0,-500] -> [320,180,-10000], forward -> [0,0,1] after reset3DView … |
| `view.set3DViewCamera` | verified | {view, eye? [x,y,z], poi? [x,y,z], zoom?} | view.get3D after set3DView custom1 shows camera eye [0,0,-500] and tilted forward as set … |
| `view.get3D` | read-ok | {comp?} → current 3D view (the active pane's), activePosition, view of each position, vie… | view, camera eye/forward/zoom, active camera layer, lights … |
| `view.addGuide` | verified | {orientation?: vertical\|horizontal, position? (comp px, or percent with percent: true),… | comp kind.guides [] -> [{vertical,320}] in .ecproj |
| `view.addPercentGuide` | verified | {orientation?: vertical\|horizontal, position? (percent of the comp)} | guides -> [{vertical:false,percent:true,25}] |
| `view.convertGuides` | verified | {comp?, to?: percent\|pixels, index?} | guides pixel -> percent (160 -> 25%) |
| `view.clearGuides` | verified | {comp?} | comp kind.guides -> null |
| `view.importGuides` | verified | {path} | after export+clearGuides: reply {imported:2}; saved comp kind.guides restored [{vertical,320},{horizontal,180}] … |
| `view.exportGuides` | verified | {path} | file written: effectcraftGuides 1, 2 guides + width/height |
| `view.res.full` | verified | {comp?} | saved comp kind.resolution added 'Full' … |
| `view.res.half` | verified | {comp?} | saved comp kind.resolution added 'Half' … |
| `view.res.third` | verified | {comp?} | saved comp kind.resolution added 'Third' … |
| `view.res.quarter` | verified | {comp?} | saved comp kind.resolution added 'Quarter' … |
| `view.res.custom` | verified | {factor?: 1..40 (render every n-th pixel), comp?} | factor 2 -> saved comp kind.resolution 'Half' … |
| `view.res.auto` | verified | {comp?} | after view.res.quarter: resolution cleared back to default (saved resolution removed); returns {factor:null, resolution:'Auto'} … |
| `view.layout` | verified | {views: 1\|2\|4} (2 views show the left and right panes: the right one becomes active whe… | editor.state.view_layout 1 -> 2 … |
| `view.shareViewOptions` | verified | {value?} | editor.state.share_view_options false -> true … |
| `view.extendedViewer` | not proved | {value?} | toggles true then false; no reader beyond the toggle reply |
| `view.setRegionOfInterest` | verified | {rect?: [x, y, w, h] \| null} | editor.state region_of_interest -> [10,10,100,100] |
| `view.snapping` | verified | {value?} | editor.state snapping true -> false |
| `view.snappingOptions` | verified | {edgesExtended? (Snap Edges Extended), collapsedFeatures? (Snap to Features in Collapsed… | getter shows edgesExtended true -> false |
| `view.displayColorManagement` | verified | {value?} | displayColor.displayColorManagement -> false |
| `view.simulateOutput` | verified | {profile: none\|rec709\|ntsc\|pal\|mac18\|srgb\|rec2020\|p3\|linear\|myCustom\|custom, pr… | displayColor.simulation.profile -> rec709 |
| `view.customRgb` | verified | {name?, red?/green?/blue?/white?: [x, y] (CIE xy), gamma?, srgbCurve?: bool, icc?: path (… | displayColor customRgb active,name TestRGB |
| `view.splitLockedViewer` | verified | {comp?, view?: 3D view id} | editor.state locked_viewer -> {comp 1, view Front} |
| `view.closeLockedViewer` | verified |  | precondition: splitLockedViewer ran first; "no locked viewer" before -> {"closed":true} |
| `view.displayColor` | read-ok | {} → display color management, output simulation, display profile, locked viewer | display color management, simulation profile, custom RGB definition, locked viewer |
| `view.channel` | verified | {channel: rgb\|red\|green\|blue\|alpha\|rgbStraight, colorized?, toggle?} | editor.state.viewer.channel 'Rgb' -> 'Red' … |
| `view.exposure` | verified | {stops? \| delta?} | editor.state.viewer.exposure 0.0 -> 1.0 … |
| `view.resetExposure` | verified |  | viewer.exposure 1.0 -> 0.0 after resetExposure … |
| `view.takeSnapshot` | verified | {comp?, scale?: 0.05..1} | control: view.showSnapshot alone refused 'take a snapshot first (Shift+F5)'; after takeSnapshot(scale:0.5) it returns true and viewer.show_snapshot -> true … |
| `view.showSnapshot` | verified | {value?} | true after takeSnapshot in same run |
| `view.fastPreviewMode` | verified | {mode: off\|adaptive\|draft\|fastDraft\|wireframe} | editor.state.viewer.fast_previews 'Off' -> 'Draft' … |
| `view.fastPreviews.off` | verified |  | after draft: viewer.fast_previews 'Draft' -> 'Off' … |
| `view.fastPreviews.adaptive` | verified |  | viewer.fast_previews 'Off' -> 'AdaptiveResolution' … |
| `view.fastPreviews.draft` | verified |  | viewer.fast_previews 'Off' -> 'Draft' … |
| `view.fastPreviews.fastDraft` | verified |  | viewer.fast_previews 'Off' -> 'FastDraft' … |
| `view.fastPreviews.wireframe` | verified |  | viewer.fast_previews 'Off' -> 'Wireframe' … |
| `view.channel.red` | verified |  | viewer.channel -> 'Red' … |
| `view.channel.green` | verified |  | viewer.channel -> 'Green' … |
| `view.channel.blue` | verified |  | viewer.channel -> 'Blue' … |
| `view.channel.alpha` | verified |  | viewer.channel -> 'Alpha' … |
| `view.channel.redColorized` | verified |  | viewer.channel -> 'Red', colorized true … |
| `view.channel.greenColorized` | verified |  | viewer.channel -> 'Green', colorized true … |
| `view.channel.blueColorized` | verified |  | viewer.channel -> 'Blue', colorized true … |
| `view.channel.rgbStraight` | verified |  | viewer.channel -> 'RgbStraight' … |
| `view.moveGuide` | verified | {comp?, index, position (comp px), merge?} | second guide moved to 111.11% (400px of 360) |
| `view.removeGuide` | verified | {comp?, index} | second guide removed, first kept |
| `view.zoomIn` | ui-only |  | {"frontend":"view.zoomIn"} |
| `view.zoomOut` | ui-only |  | {"frontend":"view.zoomOut"} |
| `view.rulers` | ui-only | {value?} | {"frontend":"view.rulers"} |
| `view.panelBackground` | ui-only | {color?: black\|darkGray\|mediumGray\|lightGray\|white\|custom\|#hex, pick?: true} | {"frontend":"view.panelBackground"} |
| `view.guides` | ui-only | {value?} | {"frontend":"view.guides"} |
| `view.snapToGuides` | ui-only | {value?} | {"frontend":"view.snapToGuides"} |
| `view.lockGuides` | ui-only | {value?} | {"frontend":"view.lockGuides"} |
| `view.grid` | ui-only | {value?} | {"frontend":"view.grid"} |
| `view.snapToGrid` | ui-only | {value?} | {"frontend":"view.snapToGrid"} |
| `view.options` | ui-only |  | {"frontend":"view.options"} |
| `view.layerControls` | ui-only | {value?} | {"frontend":"view.layerControls"} |
| `view.fullScreen` | ui-only |  | {"frontend":"view.fullScreen"} |
| `view.newViewer` | ui-only | {} — another Composition viewer of the active comp; the one in use is locked | {"frontend":"view.newViewer"} |
| `view.assign3dShortcut` | verified | {slot: F10\|F11\|F12, comp?} | keys [F10,F12], replaced [Front] |

## camera (20)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `camera.fromView` | verified | {comp?} | precondition: view.3d.front; {from:"front", layer:224} |
| `camera.orbit` | verified | {yaw\|dx deg, pitch\|dy deg, mode?: aroundCursor\|aroundScene\|aroundCameraPoi (default;… | camera position/poi changed [320,180,-800] -> [474,180,-875] |
| `camera.pan` | verified | {dx, dy (comp px), mode?: underCursor\|cameraPoi (default; alias toCameraTarget), cursor?… | poi/position changed again (see result) |
| `camera.dolly` | verified | {amount (px, + = forward), mode?: towardsCursor\|toCursor\|toCameraPoi (alias toCameraTar… | position z -884 -> -785 |
| `camera.stereoRig` | verified | {comp?, configuration?: stereoPair\|centerRight\|centerLeft, sceneDepth? (% of comp width… | created left/right comps + layers + master |
| `camera.orbitNull` | verified | {comp?, layer?: camera (default selected/active)} | created null layer 256 at camera poi |
| `camera.fromModel` | verified | {comp?, layers?: 3D model layers (default selected)} | reply {layers:[251]}; saved comp layers 8 -> 9 … |
| `camera.linkFocusToPoi` | verified | {comp?, camera?} | focusDistance expression set |
| `camera.linkFocusToLayer` | verified | {comp?, camera?, layer?} | focusDistance expression set |
| `camera.setFocusToLayer` | verified | {comp?, camera?, layer?} | cameraOptions/focusDistance 888.89 -> 800.0 in saved project … |
| `camera.analyze` | verified | {layer?, effect?: uid\|name\|index, wait?: block until done} | after effect.apply ec.perspective.cameratracker: reply frames:72 status analyzed:true averageError 0.1118; camera.solveStatus analyzed true, 58 points … |
| `camera.cancel` | verified |  | precondition: analyze wait:false ran first; {"stopped":true} |
| `camera.solveStatus` | read-ok | {layer?, effect?} | analyzed, camera, focalLength, angle of view |
| `camera.points` | read-ok | {layer?, effect?, time?: comp seconds} → visible solved points | 58 solved points with comp/world/depth/error |
| `camera.selectPoints` | verified | {points: [id], add?, toggle?} | camera.points lists ids 2 and 3 with selected:true (45 points returned) … |
| `camera.createFromSolve` | verified | {kind: text\|solid\|null\|shadowCatcher\|camera, points?: [id] (default: selected), targe… | reply {camera:105, layers:[139], target:{...}}; saved layers 3 -> 5, Track Solid items added … |
| `camera.create` | verified | {layer?, effect?} | reply {camera:105, layers:[]}; saved comp layers 3 -> 4 … |
| `camera.exportBlender` | verified | {path: .py, comp?, layer?, effect?, sensorWidth?: mm (default 36), unitScale?: Blender un… | file 206213 bytes, 72 frames, 58 points |
| `camera.setGroundPlane` | verified | {points?: [id] (default: selected), layer?, effect?} | reply {normal:[...], origin:[...]}; camera.solveStatus groundPlane true with new camera orientation … |
| `camera.deletePoints` | verified | {points?: [id] (default: selected), layer?, effect?, wait?} | reply {deleted:[5,92,93,136,...]}; solveStatus points 58 -> 57 … |

## material (4)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `material.set` | verified | {layers?, time?, castsShadows?: off\|on\|only, acceptsShadows?: off\|on\|only, acceptsLig… | reply {set:2}; Cube metallic 0 -> 80, roughness 50 -> 20 … |
| `material.revealSource` | verified | {layer?} | reply {item:224}; editor.state.project_selection [] -> [224] … |
| `material.reset` | verified | {layers?} | after material.set 80/20: metallic 0.0, roughness 50.0 … |
| `material.duplicateAssign` | verified | {layers? (first = source)} | CamModel castsShadows set 1; duplicateAssign [CamModel,Cube]; saved Cube castsShadows 0 -> 1 … |

## light (3)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `light.fromModel` | verified | {comp?, layers?: 3D model layers (default selected)} | reply {layers:[251]}; saved comp layers 8 -> 9 … |
| `light.controlWithCamera` | verified | {comp?, layers?: lights (default selected), camera? (default active), on?: bool (default… | reply {camera:163, controlled:true, lights:[195]}; saved Light parent null -> 163, auto_orient -> Off … |
| `light.environmentBackground` | verified | {comp?, layer?: environment light (default selected / first)} | after layer.newLight Environment 'Env' + lightOptions/source=4: reply {layer:249, light:224, source:4}; saved layers 7 -> 9, Env lightOptions/source Layer 4 … |

## text (14)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `text.animatorFontAxes` | read-ok | {layer?, axis?: tag\|name (omit to list the font's axes), animator?: uid\|index (1-based;… | axes [] for Inter |
| `text.presets` | read-ok |  | returns [{id:typewriter,name:Typewriter,description}...] |
| `text.animatorProperties` | read-ok |  | returns property names anchor, position, scale, skew, rotation, opacity,... |
| `text.edit` | verified | {layer?, select?: [anchor, caret]\|"none", caret?, created?} → {layer, anchor, caret} | returns {layer:27,anchor:0,caret:8,end:8,start:0} |
| `text.endEdit` | verified |  | after text.edit + insert + endEdit, text.moveCaret refused: 'not available right now: not editing text' … |
| `text.fontFeatures` | read-ok | {layer?, font?, style?} → {family, style, features: [tags], options: {smallCaps, superscr… | family Inter with OpenType features list |
| `text.fonts` | read-ok | {query?, variable?, rescan?} → {count, families: [{family, styles, origin: bundled\|syste… | count 1, families [{family:Inter, styles:[Regular..], origin:bundled}] |
| `text.setSelection` | verified | {layer?, start, end?} \| {anchor, caret} \| {select: "all"} (character indices) | selection {start:0,end:5} in the session |
| `text.moveCaret` | verified | {to: left\|right\|wordLeft\|wordRight\|lineStart\|lineEnd\|up\|down\|paraStart\|paraEnd\|… | caret 8 -> 5 after to:end then wordLeft |
| `text.insert` | verified | {layer?, text, range?: [start, end], merge?} (replaces the selection) | with [0,5] selected, "Jane Doe" -> "HelloDoe" |
| `text.delete` | verified | {layer?, direction?: backward\|forward, word?, range?: [start, end], merge?} | with [0,4] selected, "HelloDoe" -> "oDoe" |
| `text.deleteSurrounding` | verified | {layer?, before?, after?, bytes?, merge?} (input-method replacement: the characters befor… | with [1,2] selected, "oDoe" -> "De" |
| `text.addSelector` | verified | {layer?, animator?: uid\|index (1-based; a uid match wins over an index), kind: range\|wi… | selector 179 |
| `text.removeAllAnimators` | verified | {layers?} | no animator nodes left in props |

## prop (18)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `prop.get` | read-ok | {layer?, path\|prop, time? (comp s)} | returns {animated,expression,keys[{compTime,layerTime,value,in,out}],path,type,uid,value} |
| `prop.set` | verified | {layer?, path\|prop, value, time? (layer s by default), timeBase?: layer\|comp, merge?, s… | returns 80; get -> 80 … |
| `prop.toggleAnimation` | verified | {layer?, path\|prop, value?, merge?, selected?} | rotation animated false -> true with 1 key |
| `prop.addKey` | verified | {layer?, path\|prop, time? (layer s by default), timeBase?: layer\|comp, snapToFrame?: bo… | returns key 2; get shows keys at 0 and 1.5 … |
| `prop.toggleKey` | verified | {layer?, path\|prop, selected?} | single key removed; animated true -> false |
| `prop.setExpression` | verified | {layer?, path\|prop?, expression?, enabled?} (no path/prop: the selected properties) | get expression null -> "time * 10" |
| `prop.reset` | verified | {layer?, path\|prop, default?} → removes the expression; the value becomes `default`, els… | expression -> null; value becomes the default at the CTI |
| `prop.select` | verified | {layer?, path\|prop, add?, selectKeys?} | editor.state.selected_props [] -> [[27,48]] (layer 27, prop uid 48) … |
| `prop.deselect` | verified | {layer?, path\|prop} | editor.state.selected_props [[27,48]] -> [] … |
| `prop.convertExpressionToKeyframes` | verified | {layer?, path\|prop} | returns 72; property goes from expression to 72 keys |
| `prop.renameGroup` | verified | {layer?, prop: uid, name} | returns "Soft Blur" (effect group renamed) |
| `prop.setGroupEnabled` | verified | {layer?, prop: uid, value?} | returns false |
| `prop.removeGroup` | verified | {layer?, prop: uid} | result null; the duplicate is gone |
| `prop.duplicateGroup` | verified | {layer?, prop: uid} → {prop: new uid} | returns {prop:129} |
| `prop.moveGroup` | verified | {layer?, prop: uid, parent?: destination shape Contents uid, index (1-based in destinatio… | returns 1 … |
| `prop.separateDimensions` | verified | {layer?, value?} | props split transform/position into positionX and positionY (keys carried) |
| `prop.pickWhip` | verified | {layer?, path\|prop, target: {layer, path\|prop, dimension?}, expression?, range?: [start… | returns and stores expression thisComp.layer("Blob").transform.rotation |
| `prop.editGradient` | ui-only | {layer?, path\|prop, comp?} — a gradient property; opens the Gradient Editor at the curre… | returns {"frontend":"prop.editGradient"} |

## keys (37)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `keys.toggleTransform` | verified | {layers?, prop: anchor\|position\|scale\|rotation\|opacity} (Alt+Shift+A/P/S/R/T) | returns {layer:66,prop:opacity,key:true}; Blob opacity animated false -> true with 1 key |
| `keys.select` | verified | {keys: [{layer, prop: uid \| path (or `path`), time (layer s by default) \| index (0-base… | returns 1/2/3 selected … |
| `keys.move` | verified | {delta (s), merge?} | selected key 0.75 -> 1.0 |
| `keys.delete` | verified | {keys?: [{layer, prop: uid \| path (or `path`), time \| index (0-based stored key, instea… | selected Blob opacity key deleted; animated false, 0 keys … |
| `keys.easyEase` | verified | {which?: both\|in\|out} | 3 keys Linear -> Bezier in and out |
| `keys.easyEaseIn` | verified |  | selected keys in Linear -> Bezier, out unchanged |
| `keys.easyEaseOut` | verified |  | selected keys out Linear -> Bezier |
| `keys.toggleHold` | verified |  | selected key out Bezier -> Hold |
| `keys.setMuted` | verified | {muted?: bool (default true)} | returns 1 |
| `keys.interpolation` | verified | {interpolation?: linear\|bezier\|continuousBezier\|autoBezier\|hold, in?\|out?: linear\|b… | 3 keys -> Linear in/out … |
| `keys.velocity` | verified | {inSpeed?, inInfluence? %, outSpeed?, outInfluence? % (numbers or per-dimension arrays),… | selected key in/out Linear -> Bezier with 80% influence … |
| `keys.copy` | verified |  | returns 2 copied keys |
| `keys.paste` | verified | {layers?, prop?\|path?, time?} | scale keys [0,2] + pasted [2.5,4.0] (relative spacing kept) |
| `keys.selectAll` | verified | {layers?, visible?: [{layer, prop}] (every key of these properties)} | returns 4; keys.info lists the 4 keys (Title position x2, Blob opacity x2); also layers:['Title'] -> 2; old native same |
| `keys.nudge` | verified | {frames, merge?} | key 1.25 -> 1.375 |
| `keys.nudgeForward` | verified |  | key +1 frame |
| `keys.nudgeBackward` | verified |  | key -1 frame |
| `keys.nudgeForward10` | verified |  | key +10 frames (1.375 -> 1.8333 with a preceding Forward) |
| `keys.nudgeBackward10` | verified |  | key -10 frames (back to 1.375) |
| `keys.set` | verified | {layer?, path\|prop, time (layer s by default), newTime? (same base), timeBase?: layer\|c… | key time 1.0 -> 1.25 and value [300,200] |
| `keys.selectEqual` | verified |  | returns 1 (equal-valued keys) |
| `keys.selectPrevious` | verified |  | returns 3 (the key and two earlier) |
| `keys.selectFollowing` | verified |  | returns 3 (the key and two later) |
| `keys.setEase` | verified | {layer?, path\|prop, time (layer s), side: in\|out, dim?, speed?, influence? %, merge?} | that key in Linear -> Bezier |
| `keys.timeReverse` | verified |  | keys [0,1.375,1.5] -> [0,0.125,1.5] |
| `keys.info` | read-ok | {keys?: [{layer, prop, time}]} | returns per-key {layer,prop,path,compTime,value,in,out,temporal,spatial,inEase,outEase,...} |
| `keys.wiggle` | verified | {apply?: spatial\|temporal, noise?: smooth\|jagged, dimensions?: one\|same\|independent,… | returns {before:3,after:9}; position keys became 9 |
| `keys.smooth` | verified | {tolerance? (property units, 1)} | returns {before:7,after:3} with 4 keys selected |
| `keys.deselectAll` | verified |  | keys.info -> [] after selecting 1 |
| `keys.exponentialScale` | verified | {} — two selected Scale keys | returns {properties:1}; two selected Scale keys get nonzero speeds |
| `keys.setLabel` | verified | {label: name\|none\|0–16} | returns {keys:1,label:Blue} |
| `keys.selectLabelGroup` | verified | {scope: selected\|all\|visibleSelected\|visibleAll, visible?: [prop uid]} | returns {keys:1} |
| `keys.transform` | verified | {timeScale?, timeAnchor? (comp s), timeOffset? (s), valueScale?, valueAnchor?, valueOffse… | returns {keys:2}; key 1.5 -> 3.0 |
| `keys.setSpatialTangents` | verified | {layer?, path\|prop, time (layer s), in?: [dx,dy,dz?], out?, break?, merge?} | returns {in:[10,5,0],out:[-10,-5,0]} |
| `keys.quickOffset` | verified | {delta (comp s: the last layer's keys' move), merge?, fromStart?: bool (with merge: delta… | with keys on Title then Blob selected: offsets [{Title,0},{Blob,0.5}]; Blob key 0 -> 0.5 |
| `keys.audioToKeyframes` | verified | {comp?} | returns {frames:72, layer:146, peak:0.0}; creates an Audio Amplitude null |
| `keys.rpfCameraImport` | verified | {path: .json\|.csv camera data, comp?} | returns {keyframes:2, layer:164} |

## project (13)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `project.select` | verified | {items: [id\|name], add?} | returns [1]; project.summary activeComp resolves |
| `project.rename` | verified | {item?: id\|name (default: selected), name} | summary item name Inner -> Inner Comp |
| `project.move` | verified | {items?: [id\|name] (default: selected), folder: id\|name\|null (root)} | returns {moved:1} |
| `project.setLabel` | verified | {items?, label: name\|index} | summary label Sandstone -> Pink |
| `project.setComment` | verified | {items?, comment} | item.metadata item.comment -> "hero comp" |
| `project.delete` | verified | {items?: [id\|name] (default: selected)} (folders with their contents; layers using the i… | returns 2 (folder and its BG solid item) |
| `project.usage` | read-ok | {items?: [id\|name] (default: selected)} → {items, layers, comps} that deleting them remo… | returns {items:1,layers:0,comps:0} |
| `project.usedIn` | read-ok | {item?: id\|name (default: selected)} → {item, count, comps: [{id, name, layers}]} | returns {item:123,count:0,comps:[]} |
| `project.duplicate` | verified | {items?: [id\|name] (default: selected)} → {items} | returns {items:[248]}; "Main 2" appears |
| `project.summary` | read-ok |  | returns {activeComp,bitDepth,dirty,items[{id,name,type,label,parent,size,layers,missing}]} |
| `project.newFolder` | verified | {name?, parent?, items?: [id\|name] (moved into it)} | returns {item:124} |
| `project.deleteWithoutConfirmation` | ui-only | {} — the Project panel's selection, with the layers that use it; one undo step | returns {"frontend":"project.deleteWithoutConfirmation"} |
| `project.setProjectComment` | verified | {comment} | item.metadata project.comment -> "Example Corp spot" |

## motion (1)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `motion.sketch` | verified | {layer?, points: [[t, x, y]…] (t = capture seconds) \| [[x, y]…] (one per frame), start?… | reply {keys:8}; saved Title position keys added … |

## markers (5)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `markers.list` | read-ok | {layer? (omit for composition markers)} | returns marker objects {index,time,comment,chapter,label,url,duration,cuePoint}; layer? lists layer markers |
| `markers.nested` | verified | {layer: a precomp layer, comp?} — its comp's markers at their times in this comp (as on t… | returns the Hero comp's marker at nestedTime 0.25 |
| `markers.set` | verified | {layer? (omit: comp marker), index? (0-based) \| at? (comp s) \| new?: true, time? (comp… | returns {index:0}; markers.list shows the marker at 1.0 with chapter |
| `markers.delete` | verified | {layer?, index? \| at? (comp s)} | comp marker #1 gone from markers.list |
| `markers.convert` | verified | {layer? (layer marker → comp marker), index? \| at?, toLayer? (comp marker → layer marker… | layer marker moved to the comp: comp list gains it, layer list empty |

## mask (18)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `mask.new` | verified | {layer?, vertices: [[x,y]…], inTangents?, outTangents?, closed?, mode?} | mask 129 created on Blob |
| `mask.addVertex` | verified | {layer?, mask, point: [x,y], in?, out?, index?} | returns 2; vertices 4 -> 5 |
| `mask.setVertex` | verified | {layer?, mask, index, point?, in?, out?, merge?} | vertex 0 [100,120] -> [120,140] |
| `mask.setClosed` | verified | {layer?, mask, closed?} | path closed true -> false |
| `mask.setRoundness` | verified | {layer?, mask, roundness (corner radius in px; 0 = square)} | fresh rect mask tangents [0,0] -> out [0,-5.52] |
| `mask.selectVertices` | verified | {vertices: [{layer, mask, index}], add?, toggle?} | returns 1 selected |
| `mask.moveVertices` | verified | {vertices?: [{layer, mask, index}], delta: [dx,dy], merge?} | in one run with selectVertices: vertex 1 [300,120] -> [310,120] |
| `mask.deleteVertices` | verified | {vertices?} | in one run with selectVertices: 5 -> 4 vertices |
| `mask.convertVertex` | verified | {layer?, mask: uid (mask or shape Path item), index, smooth?} | returns {smooth:true}; vertex tangents 0 -> nonzero |
| `mask.insertVertex` | verified | {layer?, mask: uid (mask or shape Path item), segment, t?: 0..1} | returns 1; vertices 4 -> 5 |
| `mask.featherPoint.add` | verified | {layer?, mask, segment?, t?: 0..1, point?: [x,y] (layer space), radius? (px, negative = i… | returns {index:0}; list shows {radius:15,segment:0,t:0.5} |
| `mask.featherPoint.set` | verified | {layer?, mask, index, segment?, t?, point? (slide along the path), radius?, toward?: [x,y… | radius 15 -> 25 |
| `mask.featherPoint.remove` | verified | {layer?, mask, index? \| all?} | returns {remaining:0} |
| `mask.featherPoint.list` | read-ok | {layer?, mask} | returns points [{radius,tension,segment,t}] |
| `mask.remove` | verified | {layer?, mask} | masks 1 -> 0 |
| `mask.removeAll` | verified | {layer?} | masks 1 -> 0 |
| `mask.interpolate` | verified | {layer?, mask?, times?: [from, to] (s; default the selected Mask Path keys), keyframeRate… | returns {keys:23,mask:124,rate:12,vertices:80}; mask path keys 2 -> 25 |
| `mask.interpolationOptions` | verified | {keyframeRate?: n\|auto, keyframeFields?, linearVertexPaths?, bendingResistance?, quality… | returns the option set with keyframeRate 6; a read (no params) returns the stored options |

## path (7)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `path.toggleClosed` | verified |  | with the mask path property selected (prop.select masks/#1/path): returns {closed:false,paths:1}; path closed true -> false |
| `path.rotoBezier` | verified | {layer?, mask?, value?} | with the path selected: returns {rotoBezier:true} |
| `path.convertToBezier` | verified | {layer?, layers?, mask?, items?: [uid]} | returns {masks:1}; mask kind roto_bezier true -> false |
| `path.groupShapes` | verified | {layer?, items?: [uid]} | with a shape path selected: returns {group:150} |
| `path.ungroupShapes` | verified | {layer?, items?: [group uid]} | with a shape group selected: returns {ungrouped:1} |
| `path.setFirstVertex` | verified | {layer?, mask?: uid, index?} | in one run with a vertex selected: returns {first:1}; vertices reordered |
| `path.freeTransform` | verified | {layer?, mask?, scale?: % \| [x%, y%], rotation?: deg, offset?: [dx, dy], anchor?: [x, y]… | with the path selected: returns {vertices:4} |

## effect (25)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `effect.apply` | verified | {effect: id\|name (e.g. Gaussian Blur), layers?} | returns {effect:ec.blur.gaussian, effects:[124], paths:[effects/#1]}; props show the effect group |
| `effect.pickColor` | refused | {layer?, effect?: index\|uid\|name, param: id (e.g. screenColor) \| prop: uid, x, y (eff… | error: "invalid parameters for `effect.pickColor`: not a colour parameter of this effect" |
| `effect.pickCryptomatte` | not proved | {layer?, effect?: index\|uid\|name, x, y (effect space), mode?: replace\|add\|remove (def… | not exercised: refused: 'this layer has no Cryptomatte channels (a multi-layer OpenEXR with Cryptomatte, or a 3D precomp)' |
| `effect.cryptomatteAt` | read-ok | {layer?, effect?: index\|uid\|name, x, y (effect space), scale?, time?, probeOnly?: bool… | returns {pending:true} |
| `effect.applyLast` | verified | {layers?} | in one run after effect.apply: returns effects [168] (same ec.blur.gaussian) |
| `effect.removeAll` | verified | {layers?} | after effect.apply Gaussian Blur on Blob: saved Blob effects 1 -> 0 … |
| `effect.remove` | verified | {layer?, effect: index\|uid\|name} | returns 1; the effect leaves the stack (later numbering shifts) |
| `effect.toggle` | verified | {layer?, effect, value?} | returns false; props effect enabled true -> False |
| `effect.setLabel` | verified | {layer?, effect, label: name\|index 0-16 (None clears)} | saved effect node label -> 'Blue' … |
| `effect.reorder` | verified | {layer?, effect, index} | Brightness & Contrast moved from effects/#4 to effects/#1 |
| `effect.duplicate` | verified | {layer?, effect} | returns uid 160; "Brightness & Contrast 2" appears at effects/#2 |
| `effect.copy` | verified | {layer?, effect? \| effects?: [uid\|name\|index]} (default: the selected effects) | returns {effects:1} |
| `effect.paste` | verified | {layers?} — adds the copied effects to the layers | in one run after copy: returns {effects:[173]} |
| `effect.reset` | verified | {layer?, effect} | Brightness & Contrast brightness set 50 -> prop.get 0.0 after effect.reset … |
| `effect.swapTintColors` | verified | {comp?, layer?, effect?: index\|uid\|name} — swaps Tint's Map Black To and Map White To a… | returns {effect:128}; Tint black [0,0,0]->[1,1,1], white [1,1,1]->[0,0,0] |
| `effect.list` | read-ok | {filter?} → [{params: [{id, name, type, default, options?, min?, max?, sliderMin?, slider… | returns 308 effects with params [{id,name,type,default,options,min,max}] |
| `effect.warning` | read-ok | {layer?, effect?: index\|uid\|name (default: the selected effect), time?} → {effect, warn… | returns {effect, warning:null} |
| `effect.plugins.list` | read-ok | {} → {api, wasm, helpers, plugins: [{id, name, category, version, author, source, params,… | returns {api:2,helpers:true,wasm:true,plugins:[]} |
| `effect.plugins.load` | refused | {path (.wasm / .wat plug-in, WebAssembly ABI 1 or 2) \| folder (loads every .wasm in it)} | a minimal wasm: "the module exports no `ec_alloc` (or with the wrong signature)"; one without memory: "the module exports no `memory`" |
| `effect.plugins.install` | refused | {path (.wasm plug-in: copied into the Plug-ins folder and loaded on every start) \| folde… | error: "this session has no settings folder to install plug-ins into" |
| `effect.helpers.list` | read-ok | {} → {helpers: [{program, name, version, loads, running, effects, restarts, error}], bloc… | returns {helpers:[],blocked:[]} |
| `effect.helpers.scan` | read-ok | {retry?} → {paths, helpers, loaded, errors}: starts the effect helpers installed in helpe… | returns {paths:[<install>/helpers, $XDG_CONFIG_HOME/effectcraft/helpers], loaded:[], errors:[]} |
| `effect.helpers.load` | refused | {path (a file or folder an installed helper accepts, e.g. a folder of .ofx plug-ins for a… | error: "...: no effect helper loads `...` (installed helpers: Effect ▸ Scan for Effect Helpers)" |
| `effect.manage` | ui-only |  | returns {"frontend":"effect.manage"} |
| `effect.editDropdown` | verified | {layer, path?\|prop?, items: [string]} | returns {items:[A,B,C],prop:133} |

## time (17)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `time.set` | verified | {time? (s) \| frame? \| timecode?} | returns {display:"0:00:01:00",frame:24,time:1.0}; info.project.time = 1.0 |
| `time.nextFrame` | verified |  | 0 -> 0.04167 |
| `time.previousFrame` | verified |  | 0.4583 -> 0.4167 |
| `time.forward10` | verified |  | 0.04167 -> 0.4583 (10 frames) |
| `time.back10` | verified |  | 0.4167 -> 0 |
| `time.step` | verified | {frames} | 0 -> 0.2083 |
| `time.start` | verified |  | 2.9583 -> 0 |
| `time.end` | verified |  | 0 -> 2.9583 (last frame, not the 3.0 end) |
| `time.workAreaStart` | verified |  | -> 0.5 (work area start) |
| `time.workAreaEnd` | verified |  | -> 2.4583 (last frame inside the 2.5 work-area end) |
| `time.previousInOut` | verified |  | from 2.4 -> 1.0 (Title's in point, all layers' In/Out considered) |
| `time.nextInOut` | verified |  | from 1.0 -> 1.9583 (Title's out point, last frame) |
| `time.layerIn` | verified |  | in one run with layer.select Title: 1.5 -> 1.0 |
| `time.layerOut` | verified |  | in one run with layer.select Title: -> 1.9583 |
| `time.nextKey` | verified | {visible?: [{layer, prop}] (only these properties' keys, as the Timeline shows them)} | from 0 -> 0.5 -> 2.0 (Blob position keys) |
| `time.previousKey` | verified | {visible?: [{layer, prop}]} | 2.0 -> 0.5 |
| `time.go` | verified | {to: start\|end\|workStart\|workEnd\|layerIn\|layerOut\|nextInOut\|prevInOut\|nextKey\|pr… | start 0; end 2.9583; workStart 0.5; workEnd 2.4583; layerIn 1.0; layerOut/nextInOut 1.9583; prevInOut 1.0; nextKey/prevKey moved |

## renderQueue (21)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `renderQueue.add` | verified | {comp?: id\|name, comps?: [id\|name, …] (one item each, one undo step), template?: Render… | items: 0 -> 1 (id 1, frames 24, 160x90) … |
| `renderQueue.remove` | verified | {item?: id, index?: n, items?: [id, …]} | remaining: 2 (list shows the item gone) … |
| `renderQueue.setRender` | verified | {item?\|index?\|items?: [id, …], render?: bool (toggles the first)} | renderQueue.list item render false, status Unqueued; saved render_queue … |
| `renderQueue.setRenderSettings` | verified | {item?\|index?\|items?: [id, …], template?: name, quality?: best\|draft, resolution?: ful… | renderQueue.list item settings quality 'Draft' … |
| `renderQueue.setOutputModule` | verified | {item?\|index?\|items?: [id, …], module?: n (1 = first), template?: name, format?: h264\|… | renderQueue.list item output format JpegSequence … |
| `renderQueue.setOutput` | verified | {item?\|index?\|items?: [id, …], module?: n, path?: file path or template like [compName]… | output/logPath changed q1 -> q1b … |
| `renderQueue.move` | verified | {item?\|index?\|items?: [id, …], to: n (1-based; the moved items stay together)} | renderQueue.list order swapped (rq2 then rq1) … |
| `renderQueue.duplicate` | verified | {item?\|index?} | new item 3 at index 2 |
| `renderQueue.render` | verified | {wait?: bool (default true; the UI renders in the background), allowMissing?: bool (defau… | 24 files q1b_00000..00023.jpg (160x90, ffprobe) … |
| `renderQueue.stop` | verified |  | precondition: render wait:false ran first; {"stopped":true}; q3.mp4 never written |
| `renderQueue.list` | read-ok |  | items[] with settings, logPath, last_output |
| `renderQueue.progress` | verified |  | empty queue -> {lastItem:null,rendering:false}; after add+render wait:false -> {rendering:true, framesDone:0, itemsTotal:0,...} |
| `renderQueue.templates` | read-ok |  | defaults + render-settings/output-module template names |
| `renderQueue.saveTemplate` | verified | {kind: renderSettings\|outputModule, name, item?\|index? (save from this item), from?: te… | renderQueue.templates lists TestRS (builtin:false); saved render_templates … |
| `renderQueue.deleteTemplate` | verified | {kind: renderSettings\|outputModule, name} | after save: TestRS gone from renderQueue.templates … |
| `renderQueue.setTemplateDefault` | verified | {kind: renderSettings\|outputModule, slot: movie\|still\|preRender\|movieProxy\|stillProx… | after save: templates.defaults.renderSettings.Movie -> TestRS … |
| `renderQueue.applyTemplate` | verified | {item?\|index?\|items?: [id, …], renderSettings?: template name, outputModule?: template… | item re-read shows applied settings … |
| `renderQueue.setLog` | verified | {item?\|index?\|items?: [id, …], log: errorsOnly\|plusSettings\|plusPerFrameInfo} | log: ErrorsOnly -> PlusPerFrameInfo … |
| `renderQueue.setNotify` | verified | {notify?: bool (toggles)} | saved project render_prefs {notify:true} … |
| `renderQueue.setOverflowFolders` | verified | {folders: [path, …] (used in order when the output volume is full)} | saved render_prefs {notify:false, overflow_folders:[.../overflow]} … |
| `renderQueue.formats` | read-ok |  | codec profiles, exr compression, bit depths lists |

## help (14)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `help.docs` | read-ok | {page?: help\|scripting\|expressions\|effects\|agents} | URL to README; page scripting/expressions/effects/agents map to docs/ files |
| `help.discord` | read-ok |  | {"url":"https://discord.gg/artcraft"} |
| `help.website` | read-ok |  | {"url":"https://getartcraft.com"} |
| `help.appPage` | read-ok |  | {"url":".../apps/effectcraft"} |
| `help.github` | read-ok |  | {"url":"github.com/storytold/effectcraft"} |
| `help.onlineTutorials` | read-ok |  | {"url":".../apps/effectcraft"} |
| `help.inAppTutorials` | ui-only | {} → the Home screen's Learn tab | {"frontend":"help.inAppTutorials"} |
| `help.reportIssue` | read-ok |  | {"url":".../issues"} |
| `help.sibling` | read-ok | {app: photocraft\|vectorcraft\|filmcraft\|lightcraft\|pdfcraft\|designcraft, kind?: page\… | {"url":".../apps/photocraft"} |
| `help.exportRepro` | verified | {path? (default: Repros in the settings folder)} → {path, steps}: the steps since the pro… | file written, steps:1 |
| `help.enableLogging` | not proved | {on?} | accepted {enabled:true,path:'/tmp/Logs/EffectCraft Log.txt'} (Flatpak private /tmp; no host /tmp/Logs created); no getter to read it back |
| `help.revealLogFile` | read-ok |  | {"path":"/tmp/Logs/EffectCraft Log.txt","url":"file:///tmp/Logs"} |
| `help.systemReport` | read-ok | {quiet?} | same as systemInfo |
| `help.systemInfo` | read-ok |  | app version, cpu, cores, caches, export formats |

## journal (1)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `journal.export` | verified | {path? (write the script there)} → {script, steps} or {path, steps}: the commands run sin… | returns {script: JSONL replay script stamped with the app version, commands only} … |

## command (2)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `command.list` | read-ok | {filter?, enabledOnly?, schemas? (add each command's params JSON Schema)} | commands with id/label/menu/params/shortcut/enabled |
| `command.describe` | read-ok | {command} → id, label, menu, shortcut, params doc, JSON `schema`, enabled | full params doc + schema |

## app (12)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `app.capabilities` | read-ok | {} → version, command/effect counts, export formats, parity summary | version, 766 commands, 308 effects, export formats, parity |
| `app.about` | ui-only |  | {"frontend":"app.about"} |
| `app.settings` | ui-only | {page?: general\|startup\|project\|composition\|previews\|appearance\|grids\|labels\|type… | {"frontend":"app.settings"} |
| `app.gpuInfo` | ui-only |  | {"frontend":"app.gpuInfo"} |
| `app.hide` | ui-only |  | {"frontend":"app.hide"} |
| `app.hideOthers` | ui-only |  | {"frontend":"app.hideOthers"} |
| `app.showAll` | ui-only |  | {"frontend":"app.showAll"} |
| `app.quit` | ui-only |  | {"frontend":"app.quit"} |
| `app.commandPalette` | ui-only | {query?} | {"frontend":"app.commandPalette"} |
| `app.keyboardShortcuts` | ui-only |  | {"frontend":"app.keyboardShortcuts"} |
| `app.templates` | ui-only | {kind: renderSettings\|outputModule} | {"frontend":"app.templates"} |
| `app.find` | ui-only | {query?: string, status?: all\|available\|missing} | {"frontend":"app.find"} |

## editor (1)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `editor.state` | read-ok |  | active comp, selections, content_fill, viewer, times, mask interp |

## engine (1)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `engine.batch` | verified | {steps: [{command, params?}], label? (undo step name, default Batch), atomic?: bool (defa… | results [{layer:225}], steps 1 |

## anim (9)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `anim.savePreset` | verified | {path (.ecpreset), name?} — saves the selected properties/effects; a text animator with a… | with a property selected: {properties:1,effects:0,textAnimators:0}; a 36 KB file was written |
| `anim.applyPreset` | verified | {path \| preset, layers?} — saved effects and text animators are added to each layer, wit… | returns {applied:1,skipped:[]}; Blob scale becomes keyed |
| `anim.addKeyframe` | verified | {} — keys the selected properties at the CTI | in one run with a property selected: returns {keys:1} at the CTI |
| `anim.reveal` | verified | {kind: keyframes\|animation\|modified} | returns {props:[{layer,prop}...]} for animated properties |
| `anim.applyBuiltinPreset` | verified | {preset: id\|name (see anim.builtinPresets), layers?} | returns {preset:fadeIn,effects:[]}; Title opacity gains 2 keys |
| `anim.builtinPresets` | read-ok | {category?} | returns built-in presets [{id,name,category,description,direction}] |
| `anim.browsePresets` | ui-only |  | returns {"frontend":"anim.browsePresets"} |
| `anim.applyRecentPreset` | verified | {index? \| path?, layers?} | returns {applied:1,skipped:[]} |
| `anim.clearRecentPresets` | refused |  | error: "command `anim.clearRecentPresets` is not available right now: no recent animation presets" |

## shape (8)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `shape.newPath` | verified | {layer?, vertices: [[x,y]…], inTangents?, outTangents?, closed?, space?: comp\|layer, fil… | group 160, path 150 |
| `shape.fillStroke` | verified | {layers?, fillType?: none\|solid\|linear\|radial, strokeType?, fill?: color, stroke?: col… | returns strokeType solid, strokeWidth 4, stroke color; stroke prop width 4 [[props]] |
| `shape.dashes.add` | verified | {layer?, prop?: stroke uid} | returns {added:"dash"} |
| `shape.dashes.remove` | verified | {layer?, prop?: stroke uid} | returns {removed:"dash"} |
| `shape.stroke.taper` | verified | {layer?, prop?: stroke uid, units?: pixels\|percent, startLength?, endLength?, startWidth… | props stroke/taper/startLength 0 -> 10, endLength 0 -> 10 |
| `shape.stroke.wave` | verified | {layer?, prop?: stroke uid, amount? (%), units?: pixels\|cycles, wavelength?, cycles?, ph… | returns {stroke:281,wave:{amount:20,cycles:2}} |
| `shape.newShape` | verified | {layer?, kind?: rect\|rounded\|ellipse\|polygon\|star, size? [w,h], position? [x,y] (the… | group 187 |
| `shape.toolOptions` | read-ok | {createsMask?: bool (Tool Creates Mask with a shape layer selected), fill?: [r,g,b]\|#hex… | returns {createsMask,fill,stroke,strokeWidth} defaults |

## footage (12)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `footage.check` | verified | {items?: [id], wait?} — look for every footage file (in the background unless `wait`), fl… | returns {checked:5,missing:0,probed:1,relinked:1} … |
| `footage.reloadChanged` | read-ok | {} — reload the footage whose file changed on disk since it was last seen (size or modifi… | returns {files:0,reloaded:0} |
| `footage.relink` | verified | {item, path} — point a footage item at its file's new location (keeps the interpretation)… | returns {relinked:[124],stillMissing:1} |
| `footage.missing` | read-ok | {} → {missing: [{item, name, path}]} | returns {missing:[{item:159,name:"Fill 1 [clip.mp4]",path:.../work/work/Fill/...}]} |
| `footage.open` | verified | {item: id\|name} | returns {item:124,time:0,inPoint:null,outPoint:null}; footage.info then returns the panel data |
| `footage.info` | read-ok |  | with the footage open: {duration:3,frame,frameRate,in,out,time,timecode,problem} |
| `footage.setTime` | verified | {time? (s, source) \| frame?} | in one run with the footage open: returns 1.0; info frame 24 |
| `footage.setIn` | verified | {time? \| frame? (default: the panel's time)} | returns inPoint 127008000000; info in 0.5 |
| `footage.setOut` | verified | {time? \| frame? (default: the panel's time)} | returns outPoint 518616000000; info out 2.0417 |
| `footage.clearInOut` | verified |  | info in/out -> null |
| `footage.overlayEdit` | verified | {item?, comp?, in? (s), out? (s), at? (comp s; default the current time)} | returns {layer:233,duration:1.5,in:0}; new layer "clip.mp4 2" in 0 out 1.5 |
| `footage.rippleInsertEdit` | verified | {item?, comp?, in? (s), out? (s), at? (comp s; default the current time)} | in one run at CTI 1: {layer:459,in:1.0,duration:1.5}; surrounding layers split and pushed right |

## script (4)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `script.run` | verified | {code (JavaScript: app, app.project, CompItem, Layer, Property… like After Effects script… | returns {ok:true, result:3, error:null} for app.project.numItems … |
| `script.settings.get` | verified | {section, key} → {have, value} (app.settings.haveSetting / getSetting) | after script.settings.save test/k1=v1 in the same run: returns {have:true, value:'v1'} … |
| `script.settings.save` | verified | {section, key, value (text)} → kept in the settings store (app.settings.saveSetting) | get -> {have:true,value:"v1"} |
| `script.runTasks` | not proved | {} → runs the app.scheduleTask tasks that are due (frontends do it every frame) → {ran, o… | not exercised: runTasks -> {ran:0,next:null,errors:[],output:[]}; app.scheduleTask inside script.run ran inline (output 'task ran') - no due task reachable for runTasks |

## paths (3)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `paths.pointsFollowNulls` | verified | {layer?, path?\|prop?, pins?: [uid \| name…]} → a null per vertex (or Position / Advanced… | nulls [129,141,153,165] created |
| `paths.nullsFollowPoints` | verified | {layer?, path?\|prop?, pins?: [uid \| name…]} → a null per vertex (or puppet pin) followi… | nulls [177,189,201,213] created |
| `paths.tracePath` | verified | {layer?, path?\|prop?, loop?: bool} → a null moving along the path (Progress slider) | null 225 "Trace Blob: Mask 1" created |

## effects (1)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `effects.copyPresetsFolderPath` | ui-only |  | returns {"frontend":"effects.copyPresetsFolderPath"} |

## playback (6)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `playback.toggle` | ui-only | {shortcut?: spacebar\|shiftSpacebar\|numpad0\|shiftNumpad0\|altNumpad0 (whose Preview pan… | {"frontend":"playback.toggle"} |
| `playback.cacheWhenIdle` | ui-only | {value?} | {"frontend":"playback.cacheWhenIdle"} |
| `playback.audio` | ui-only | {value?: include audio in previews} | {"frontend":"playback.audio"} |
| `playback.scrubAudio` | ui-only | {time? (s, default the current time)} — plays one frame of the comp's audio there (Ctrl/C… | {"frontend":"playback.scrubAudio"} |
| `playback.settings.get` | read-ok | {shortcut?: spacebar\|shiftSpacebar\|numpad0\|shiftNumpad0\|altNumpad0 (default: the one… | options + plan {start,end,fps,step} |
| `playback.settings.set` | verified | {shortcut?, current?: shortcut shown in the panel, reset?: bool, values?: {…}, includeVid… | getter loop true -> false |

## window (9)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `window.panel` | ui-only | {panel: project\|effectControls\|composition\|layer\|timeline\|info\|audio\|preview\|effe… | {"frontend":"window.panel"} |
| `window.workspace` | ui-only | {name: Default\|Standard\|Small Screen\|Animation\|Effects\|Motion Tracking\|Paint\|Text\… | {"frontend":"window.workspace"} |
| `window.saveWorkspace` | ui-only |  | {"frontend":"window.saveWorkspace"} |
| `window.saveWorkspaceAs` | ui-only | {name} | {"frontend":"window.saveWorkspaceAs"} |
| `window.editWorkspaces` | ui-only | {name, rename?: new name, delete?: bool} | {"frontend":"window.editWorkspaces"} |
| `window.resetWorkspace` | ui-only |  | {"frontend":"window.resetWorkspace"} |
| `window.assignWorkspaceShortcut` | verified | {slot: Shift+F10\|Shift+F11\|Shift+F12, workspace?} | keys [Shift+F10], replaced [Default] |
| `window.scriptPanel` | refused | {name (a script in the ScriptUI Panels folder, e.g. `Layer Tools.jsx`, or `Folder/Panel.j… | "no ScriptUI panel `Test.jsx`" |
| `window.restoreScriptPanels` | read-ok | {} → reopens the ScriptUI panels open when EffectCraft last quit (frontends call it at la… | {opened:[],failed:[]} |

## timeline (1)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `timeline.revealMask` | ui-only | {comp, layer, mask, projectEpoch} — engine-supplied creation identity | {"frontend":"timeline.revealMask"} |

## track (22)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `track.motion` | verified | {layer?} | reply {tracker:83, name:Tracker 1}; track.status lists Tracker 1 … |
| `track.stabilize` | verified | {layer?} | track.status lists Tracker 1 … |
| `track.new` | verified | {layer?, kind?: transform\|stabilize\|affine\|perspective\|raw, position?, rotation?, sca… | reply {tracker:83, points:1, name:Tracker 1}; track.status lists Tracker 1; layer props gained tracker group … |
| `track.property` | verified | {layer?, source?: layer} | source=clip.mp4: reply {tracker:83}; track.status lists the property tracker … |
| `track.select` | verified | {layer?, tracker?: uid\|name\|#n} | editor.state.current_track null -> [3,83] … |
| `track.setType` | verified | {layer?, tracker?, kind?: transform\|stabilize\|affine\|perspective\|raw, position?, rota… | status settings.kind transform -> stabilize |
| `track.setTarget` | verified | {layer?, tracker?, target: layer\|null} | tracker settings target 71 (Null layer id) in track.status … |
| `track.options` | verified | {layer?, tracker?, name?, channel?: rgb\|luminance\|saturation, blur? (px, 0 = off), enha… | channel/blur echoed back |
| `track.setPoint` | verified | {layer?, tracker?, point: n (1-based), center?: [x,y], featureSize?: [w,h], searchOffset?… | status track point center [160,90] -> [300,150] |
| `track.analyze` | verified | {layer?, tracker?, direction?: forward\|backward\|frameForward\|frameBackward, start? (s)… | reply {frames:71, start:0, end:2.958}; track.status Track Point 1 keys 0 -> 72 … |
| `track.stop` | verified |  | precondition: analyze wait:false ran first; {"stopped":true} |
| `track.apply` | verified | {layer?, tracker?, dimensions?: xy\|x\|y} | reply {frames:72}; saved Null layer transform/position keys added … |
| `track.reset` | verified | {layer?, tracker?} | status track point keys tracked -> 0 |
| `track.delete` | verified | {layer?, tracker?} | status tracker key gone after delete |
| `track.editTargetDialog` | ui-only |  | {"frontend":"track.editTargetDialog"} |
| `track.optionsDialog` | ui-only |  | {"frontend":"track.optionsDialog"} |
| `track.status` | read-ok | {layer?, tracker?} | tracker, points, settings, trackers list |
| `track.mask` | verified | {layer?, mask?: uid\|index\|name, method?: position\|positionScale\|positionScaleRotation… | reply {mask:83, frames:71, method:position}; saved clip mask path keys added … |
| `track.maskMethod` | verified | {method: position\|positionScale\|positionScaleRotation\|positionScaleRotationSkew\|persp… | returns "position" |
| `track.extractFaceMeasurements` | refused | {layer?} → keys a Face Measurements effect from the layer's Face Track Points (one key pe… | "the layer has no Face Track Points" |
| `track.warpStabilizer` | verified | {layer?, wait?} | reply {effect:50, frames:72}; Warp Stabilizer effect added; warp.status analyzed:true … |
| `track.camera` | verified | {layer?, shotType?: fixed\|variable\|specify, aov?: degrees, solveMethod?: auto\|typical\… | status.analyzed true, camera solved |

## warp (3)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `warp.analyze` | verified | {layer?, effect?: uid\|name\|index, wait?: block until done} | after track.warpStabilizer wait:true: reply {frames:72, status:{analyzed:true, autoScale:117.57,...}}; warp.status analyzed:true … |
| `warp.cancel` | verified |  | precondition: analyze wait:false ran first; {"stopped":true} |
| `warp.status` | read-ok | {layer?, effect?} | analyzed, warp matrix, features, inliers |

## objectMatte (5)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `objectMatte.apply` | verified | {layer?, effect? (uid: re-prompt this Object Matte instead of adding one), point: [x, y]… | reply {effect:50, span:[-30,30], track:true}; effect added; objectMatte.status pending:true … |
| `objectMatte.propagate` | verified | {layer?, effect?, direction?: forward\|backward\|both, wait?: block until done} (a backgr… | status computed [0..30] |
| `objectMatte.freeze` | verified | {layer?, effect?, wait?} | after objectMatte.apply: reply frozen:true frames:31; objectMatte.status frozen true … |
| `objectMatte.unfreeze` | verified | {layer?, effect?} | after apply+freeze: objectMatte.status frozen true -> false … |
| `objectMatte.status` | read-ok | {layer?, effect?}: the job's progress, whether the instance is frozen, its frames and whi… | frames, computed list, reach, track |

## paint (6)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `paint.stroke` | verified | {layer?, kind?: brush\|clone\|eraser, points: [[x,y,pressure?],…] (effect space), time? (… | reply {effect:224, stroke:226}; saved BG Paint effect with 'Brush 1' … |
| `paint.options` | verified | {color?, background?, opacity?, flow?, mode?, channels?, durationMode?, customFrames?, er… | editor.state.paint color -> [1,0,0,1], diameter 10 -> 12, hardness 100 -> 80 … |
| `paint.brushPreset` | verified | {preset?: index \| name} | editor.state.paint preset -> 1, diameter -> 3.0 ('Hard Round 3 px') … |
| `paint.setCloneSource` | verified | {layer?, point: [x,y]} | options clonePoint [50,50], cloneSource 4 |
| `paint.removeStroke` | verified | {layer?, stroke: uid \| name} | saved BG Paint effect: 'Brush 1' child removed (paint.stroke then paint.removeStroke) … |
| `paint.presets` | read-ok |  | brush list (name, diameter, hardness, index) |

## puppet (10)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `puppet.addPin` | verified | {layer?, kind?: position\|advanced\|bend\|starch\|overlap, position: [x,y] (effect space)… | reply {pin:232, mesh:226, rest:[320,180]}; puppet.info lists the pin … |
| `puppet.movePin` | verified | {layer?, pin: uid \| name, position: [x,y], time? \| frame?, merge?, place?, madeMesh?: u… | status pin position [320,180] -> [350,180] … |
| `puppet.setPin` | verified | {layer?, pin: uid \| name, position?, scale? (%), rotation? (°), amount? (%), extent? (px… | puppet.info deformed mesh vertices changed after setPin scale 90 rotation 5 (e.g. [287.39,157.94] -> [289.44,155.49]) … |
| `puppet.removePin` | verified | {layer?, pin?: uid \| name, pins?: [uid \| name…]} (default: the selected pins) | reply {removed:1}; puppet.info pins 1 -> 0 … |
| `puppet.selectPins` | not proved | {layer?, pins: [uid \| name…] ([] deselects), add?, toggle?} | returns {pins:[251]} echo; puppet.info/editor.state expose no pin selection readback |
| `puppet.mesh` | verified | {layer?, mesh?: uid, density?, expansion?, triangles?, showMesh?, time?, merge?} | editor.state.puppet density 50 -> 8.0, expansion 3; mesh rebuilt … |
| `puppet.info` | read-ok | {layer?, time? \| frame?} | meshes, deformed vertices, pins with rest positions |
| `puppet.recordPin` | verified | {layer?, pin: uid \| name, samples: [[t, x, y]…] (t = seconds since the drag began, effec… | reply {keys:3, frames:25, start:0, end:1}; saved Puppet effect Mesh 1 position keys (e.g. [400,220] at 1 s) … |
| `puppet.follow` | verified | {layer?, leader?: uid \| name (default: the first selected pin), pins?: [uid \| name…] (d… | reply {leader:232, pins:[{delay:0.1, pin:242}]}; saved follower pin position expression '// Follow-Through: trails "Puppet Pin 1" by 0.1 s' … |
| `puppet.recordOptions` | verified | {speed? (%, 100), smoothing? (0-100), useDraftDeformation?, showMesh?} | echoed back |

## liquify (2)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `liquify.stroke` | verified | {layer?, effect?: uid\|@uid, tool?: warp\|turbulence\|twirlClockwise\|twirlCounterclockwi… | strokes 1 -> 2 … |
| `liquify.clear` | verified | {layer?, effect?: uid\|@uid} | next stroke restarts at strokes:1 … |

## prefs (5)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `prefs.get` | read-ok | {key?: e.g. general.undoLevels (omit for all settings)} | value 32; whole settings tree without key |
| `prefs.set` | verified | {key, value, values?: {key: value}} | prefs.get 32 -> 77 in same run |
| `prefs.reset` | verified | {page?: general\|labels\|project\|…} | prefs.set 77 -> get 77 -> prefs.reset general -> get 32 … |
| `prefs.open` | ui-only | {page?: general\|startup\|project\|composition\|previews\|appearance\|grids\|labels\|type… | {"frontend":"app.settings"} |
| `prefs.pages` | read-ok |  | pages with items, labels, options |

## shortcuts (7)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `shortcuts.list` | read-ok | {query?, keys?, assigned?: bool} | commands with keys, defaults, scope |
| `shortcuts.set` | verified | {command, params?, keys: "Cmd+Shift+K" \| [keys] \| null} | shortcuts.list keys Cmd+S -> Cmd+Shift+K |
| `shortcuts.reset` | verified | {command?, params?} | shortcuts.set Cmd+Shift+K -> reset -> shortcuts.list Cmd+S … |
| `shortcuts.preset` | verified | {op: select\|new\|duplicate\|delete\|rename, name?, from?, newName?} | presets ["EffectCraft Default","TestPreset"] |
| `shortcuts.export` | verified | {preset?, path?} | file written (preset "EffectCraft Default") |
| `shortcuts.import` | verified | {path? \| preset?: exported document, name?} | exported a preset with file.save=Cmd+Shift+K; after import in a new process shortcuts.list query Save shows Cmd+Shift+K (preset Custom) … |
| `shortcuts.conflicts` | read-ok |  | [] (none) |

## essential (22)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `essential.setPrimary` | verified | {comp} | essential.list primary 1 … |
| `essential.setName` | verified | {comp?, name} | saved comp kind.essential {name:'MainRenamed'} … |
| `essential.addProperty` | verified | {comp?, layer?, path?\|prop?: uid (default: the selected properties), name?, group?: cont… | controls: [] -> [122] |
| `essential.addMirror` | verified | {comp?, control, name?, group?, index?} | reply {control:123, of:122}; essential.list control 122 mirrors [123] … |
| `essential.linkProperty` | verified | {comp?, control, layer?, path?\|prop? (default: the selected property)} | essential.list control 122 links [{layer:71 Null, path:transform/position, prop:75}] … |
| `essential.unlinkProperty` | verified | {comp?, control, layer?, path?\|prop? (default: the selected property)} | links back to [] |
| `essential.addMedia` | verified | {layer, name?, group?} | reply {control:122}; saved essential.controls gains Media 'Backdrop' … |
| `essential.addGroup` | verified | {comp?, name?, index?} | reply {control:122}; saved essential.controls gains Group 'Extras' … |
| `essential.addComment` | verified | {comp?, text?, group?} | reply {control:122}; saved essential.controls gains Comment … |
| `essential.rename` | verified | {comp?, control, name} | list name Pos -> Position |
| `essential.remove` | verified | {comp?, control} | after addComment: reply {control:122, mirrors:[]}; essential.list controls [] … |
| `essential.move` | verified | {comp?, control, group?: id (null = top level), index?} | comment 125 became a child of group 124 |
| `essential.soloSupported` | verified | {on?} | editor.state.essential_solo false -> true … |
| `essential.exportTemplate` | verified | {comp?, path (.ectemplate), name?} | file 119259 bytes, controls 5, items 2 |
| `essential.importTemplate` | verified | {path (.ectemplate), comp?, addToComp?: bool} | export then import: reply {comp:124, items:[124,125], layer:246, name:EssTest}; saved layers 4 -> 5 + new comp … |
| `essential.set` | verified | {instance? \| layer, control: id\|name, value \| item (media)} | after importTemplate: essential.set Pos [60,60,0]; essential.instance control overridden true, value [60,60,0] … |
| `essential.pushToComp` | verified | {instance? \| layer, control? (default: all overridden)} | after importTemplate + essential.set: reply {pushed:[245]}; instance overridden false, value [60,60,0] … |
| `essential.revert` | verified | {instance? \| layer, control? (default: all overridden)} | after importTemplate + essential.set: reply {reverted:[245]}; instance value back to [320,180,0] … |
| `essential.list` | read-ok | {comp?, supported?: bool} | controls tree with ids/kinds/values |
| `essential.canAdd` | read-ok | {layer, path\|prop, as?} → {ok, type?, reason?} | returns {ok:true, type:'slider'} for Badge transform/opacity … |
| `essential.instance` | read-ok | {instance? \| layer} | controls (249 Position, 250 Headline...) with paths essential/egNNN … |
| `essential.templateInfo` | read-ok | {path} | controls with names/types/values, compName |

## expr (2)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `expr.errors` | read-ok | {comp?, time? (s)} | clean: {count:0}; after a bad expression: {count:1,errors:[{layer,layerName,message:"ReferenceError: thisIsNotDefined is not defined",path}]} |
| `expr.languageMenu` | read-ok |  | returns categories/items with label + text snippets |

## scriptui (9)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `scriptui.list` | read-ok | {} → [{window, title, kind: dialog\|palette\|window\|panel, script, modal, size}] | [] or [{window,title,kind:palette,script,modal,size}] |
| `scriptui.get` | read-ok | {window?: id \| title} → {id, title, kind, root: {id, type, name, text, value, checked, i… | full root tree: children, bounds, values |
| `scriptui.click` | verified | {window?: id \| title, widget: id \| "#id" \| properties.name \| text} (buttons, checkbox… | button onClick ran, text "Go" -> "clicked" |
| `scriptui.set` | verified | {window?, widget, value: text \| number \| bool \| item index \| item text, changing?: bo… | script read back field text "xyz" |
| `scriptui.mouse` | verified | {window?, widget, type: mousedown \| mouseup \| mousemove \| mouseover \| mouseout \| cli… | after script.run created TestPanel with button onClick setting text 'clicked': scriptui.mouse {widget:go,type:click} then script.run app._b.text -> 'clicked' … |
| `scriptui.resize` | verified | {window?, size: [width, height] (pixels)} → the window takes the size, lays itself out ag… | script read window size 300x200 |
| `scriptui.close` | verified | {window?, result? (a dialog's show() returns it; default 2 = Cancel)} | scriptui.list [] after; script continues |
| `scriptui.fileDialogs` | read-ok | {} → [{id, host, kind: open\|save\|folder, prompt, exts, label, any, many, start, shown}]… | [] (none waiting) |
| `scriptui.fileDialog` | ui-only | {id? (from scriptui.fileDialogs; default the only one), host?, paths: [path…] \| null (ca… | "no such file dialog (give `id` from scriptui.fileDialogs)" |

## jobs (3)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `jobs.list` | read-ok |  | {running:[],finished:[]} |
| `jobs.cancel` | verified | {job?: render\|track\|maskTrack\|warp\|camera\|roto\|task:<n>\|all} | queued a render (render wait:false), jobs.list shows running render job, jobs.cancel job:render -> {cancelled:true}; saved render_queue item status 'UserStopped', no output file w … |
| `jobs.wait` | read-ok |  | {"finished":[]} |

## mediaBrowser (7)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `mediaBrowser.list` | read-ok | {path?, importableOnly?, collapseSequences?: each image sequence as one entry} | entries, places, actions … |
| `mediaBrowser.go` | read-ok | {path?: folder \| "..", importableOnly?} | lists the folder |
| `mediaBrowser.addFavorite` | verified | {path?} | favorites [] -> [path] |
| `mediaBrowser.removeFavorite` | verified | {path?} | favorites -> [] |
| `mediaBrowser.import` | verified | {paths, sequence? (default true: a numbered still brings its image sequence), addToComp?,… | items [224] imported |
| `mediaBrowser.action` | refused | {action}: an action from mediaBrowser.list's `actions` (web: openFolder, addFiles, upload… | "unknown Media Browser action `openFolder`" (addFiles too) |
| `mediaBrowser.fileInfo` | read-ok | {path} | footage metadata (codec H.264, 3.0 s, size) |

## item (1)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `item.metadata` | read-ok | {item?: id\|name} | returns {item:{...}, project:{comment,bitDepth,compositions,folders,footage,items}} |

## scopes (1)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `scopes.analyze` | verified | {comp?, time?\|frame?, scope?: waveformRgb\|waveformLuma\|waveformYc\|vectorscopeYuv\|vec… | 256-bin histogram + width/height |

## contentFill (2)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `contentFill.set` | verified | {method?: object\|surface\|edgeBlend, range?: workArea\|entire, alphaExpansion? (px), lig… | echoed in editor.state content_fill |
| `contentFill.generate` | verified | {layer?, method?: object\|surface\|edgeBlend, range?: workArea\|entire, alphaExpansion? (… | 72 PNGs fill_00000..00071.png at 320x180 |

## storage (3)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `storage.info` | read-ok | {} → {available, backend, usage, quota, persisted, files: {count, bytes, media, projects,… | {available:false} |
| `storage.persist` | refused | {} → {requested, persisted} | "command `storage.persist` is not available right now: browser storage is only managed in the web app" |
| `storage.clear` | refused | {what: diskCache\|media\|projects\|autoSaves\|all} → {cleared, entries, bytes} | "browser storage is only managed in the web app" |

## learn (5)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `learn.list` | read-ok | {} → [{id, title, summary, minutes, steps}] | tutorials with id/title/minutes/steps |
| `learn.state` | read-ok | {} → {tutorial, step, steps, done, current: {title, text, target, accepts}} \| null | null when idle; current step object while running |
| `learn.start` | verified | {id} | state step 0, tutorial animate-title |
| `learn.step` | verified | {action?: next\|back\|showMe\|goto, index?} | step 0 -> 1 ("Type a title") |
| `learn.stop` | verified |  | learn.start -> learn.state running -> learn.stop -> learn.state null … |

## templates (5)

| id | status | params doc (short) | evidence |
|---|---|---|---|
| `templates.list` | read-ok | {thumbnails?: bool} → [{id, name, description, category, builtin, width, height, frameRat… | 8 builtin (lower-third, title-card, logo-reveal, kinetic-type, ...) |
| `templates.thumbnail` | read-ok | {id} → {id, width, height, rgb (hex)} | {id,width 256,height 144,rgb hex} |
| `templates.create` | verified | {id (templates.list) \| path (.ectemplate), projectPath? (save the new project there; emb… | project file written (145 KB); reply {comp:1, template:'Lower Third', footage:[]} … |
| `templates.saveAs` | refused | {name, description?, category?, overwrite?: bool (default true), embedFootage?: bool (def… | "no settings store: user templates are unavailable" |
| `templates.delete` | refused | {id: user/<file>} | "no settings store" |
