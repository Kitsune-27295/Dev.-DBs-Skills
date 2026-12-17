---
topic: perspective-and-camera
scope: Linear and atmospheric perspective, depth cues, lens/FOV model, depth of field, and camera height/angle for a single still image.
read_when: Choosing camera height, angle, lens feel, wide-angle exaggeration, and depth separation wording for the positive prompt.
---
# Perspective and Camera

## Contents
1. Definitions - 2. Rules - 3. Failure modes - 4. Prompt translation - 5. Verification checklist - Sources

## 1. Definitions
- **Eye level (EL)**: height of the viewpoint (the camera) above the ground plane, in meters or as a fraction of subject height.
- **Horizon line (HL)**: the image line where the ground plane meets the sky at infinity. Sits at EL in the picture.
- **Vanishing point (VP)**: image point where a family of parallel lines (not parallel to the picture plane) converge.
- **Picture plane**: the flat window through which the scene is projected; lines parallel to it do not converge.
- **1/2/3-point perspective**: number of VPs in use. 1 = one box face parallel to the picture plane; 2 = vertical edges parallel to the picture plane; 3 = a third VP for vertical edges (camera tilted up/down).
- **Foreshortening**: shortening of a form's apparent length when it points toward or away from the viewer.
- **Focal length (f)**: lens parameter in mm. **FOV**: angle of view in degrees. Convention here: full-frame sensor 36 x 24 mm, diagonal 43.27 mm.
- **Depth of field (DoF)**: range of distances rendered acceptably sharp. **Focus plane**: the distance that is sharpest.
- **Circle of confusion (CoC)**: largest blur spot still read as a point; depends on sensor size, enlargement and viewing distance.
- **Bokeh**: the look of out-of-focus areas (smooth vs harsh, shape of highlights). Distinct from DoF amount.
- **Dutch angle**: camera rolled about the optical axis so the horizon is tilted in frame.
- **Layout (anime)**: the drawn composition-and-perspective guide for a shot, made before final art.

## 2. Rules
1. [F] HL is EL. Everything above HL is above the camera; everything below is below. An object whose top edge sits on HL has its top at the camera height, wherever it stands on the ground.
2. [F] Same-height objects on level ground have their tops and bottoms converge toward the same HL point; objects above EL show their undersides, below EL their tops.
3. [F] VPs for horizontal edges lie on HL. Parallel edges recede to one VP; edges parallel to the picture plane stay parallel in the image.
4. [F] One-point: frontal view, receding lines meet at one central or off-center VP. Two-point: two VPs on HL, a corner faces the viewer. Three-point: the third VP is far above (looking up) or below (looking down); verticals converge.
5. [F] A level camera (no tilt) keeps verticals vertical; tilting up/down makes verticals converge (three-point).
6. [F] Apparent size falls with distance; more distant objects of the same size sit closer to HL on the ground plane (texture and object spacing compress toward HL).
7. [F] Camera height vs apparent size: a low camera (near ground) makes near objects tower over distant ones and shows more sky; a high camera shows ground area, with objects stacking up the frame by distance.
8. [C] Depth cues stack: occlusion (overlap) is the strongest ordering cue; add size gradient, texture gradient, height-in-frame, and atmospheric fade. Heuristic ranking, not a law; no source consulted ranks them.
9. [F] Foreshortening: a limb or object pointing at the camera shows its near end large and its length compressed; overlapping segments occlude each other. Strength rises when the subject is close and the lens is wide (rule 14).
10. [F] Atmospheric perspective: with distance, value range narrows (contrast drops), saturation drops, hue shifts cooler/bluer, and fine detail fades into simple masses (education pages; see also color-theory.md).
11. [C] Atmospheric fade is strongest outdoors and with haze/fog/dust; indoors or in clear air it is weak. Haze lifts the darkest values of distant objects more than it lowers the lightest.
12. [F] Full-frame FOV = 2 x atan(d / 2f), d = sensor dimension. Computed values:

| f (mm) | Horizontal (36 mm) | Vertical (24 mm) | Diagonal (43.27 mm) |
|---|---|---|---|
| 24 | 73.7 deg | 53.1 deg | 84.0 deg |
| 35 | 54.4 deg | 37.8 deg | 63.4 deg |
| 50 | 39.6 deg | 27.0 deg | 46.8 deg |
| 85 | 23.9 deg | 16.1 deg | 28.5 deg |
| 135 | 15.2 deg | 10.2 deg | 18.2 deg |

13. [F] Perspective (the relative size of near vs far things) is set only by camera position, not by focal length. Focal length sets how much of the view is captured (a crop of the same perspective). Source consensus: "lens compression" is a misnomer for a distance effect.
14. [C] Usable shorthand (distance + lens together): wide lens (24-35 mm) is used close to the subject, so near parts look large and far parts small, and faces/limbs near the lens stretch. Long lens (85-135 mm) is used from afar, so depth looks stacked and flat and background elements look large and close to the subject. Heuristic from common practice; the cause is the camera distance.
15. [C] Subject suitability: 24 mm for environments, architecture, strong action foreshortening; 35 mm for context-rich figure shots; 50 mm for neutral, near-eye-like rendering; 85 mm for flattering portraits and clean face proportions; 135 mm for isolated subjects with compressed backgrounds. Conventional pairings, not rules.
16. [F] DoF grows shallower with: wider aperture (small f-number), closer focus distance, longer focal length (same framing distance), larger sensor. Stopping down deepens DoF until diffraction softens detail.
17. [F] DoF has no hard edge; sharpness falls gradually from the focus plane, and the acceptable limit depends on CoC (so on print size and viewing distance).
18. [F] Bokeh quality depends on lens design and aperture-blade count; out-of-focus highlights take the aperture shape (round, polygonal). Small bright background points yield the most visible bokeh discs.
19. [C] Layer separation: blur the foreground and background layers away from the focus plane, keep the subject plane sharp, and add value or hue contrast between layers. Foreground blur frames the subject but can hide it; keep it sparse.
20. [C] Camera height shapes psychology: below eye level reads dominant/imposing; above reads small/vulnerable (production-layout tutorial, one source). Conventional, not universal.
21. [F] Low angle (camera below subject, looking up): HL low in frame (often below the subject), verticals converge upward, ceilings/sky visible, subject's underside seen. Worm's-eye: camera at ground level or below, extreme upward convergence, strong 3-point.
22. [F] High angle (looking down): HL high or off-frame, ground plane fills the frame, tops of heads and shoulders dominate. Bird's-eye: near-vertical view, strong downward 3-point; ground-plane geometry replaces the sky.
23. [F] Over-the-shoulder: camera sits behind and slightly above/at one subject's head height; near shoulder/head in the frame edge, far subject at the focus plane. Near subject occludes part of the frame and may be blurred.
24. [F] Dutch angle changes the tilt of the horizon without changing perspective geometry or EL; the HL becomes an inclined line and verticals tilt together.
25. [F] Very wide FOV (roughly past 90 deg diagonal) bends straight lines toward the edges (barrel/fisheye curvature); circular-frame fisheye drawing uses five or six VPs for 180 or 360 deg views.
26. [I] Hand-drawn anime layout departs from strict optics: enlarged foreground, steep convergence, and an "in-room" feel are used for effect, and a research paper on "anime perspective" describes these as non-geometric but natural-looking (SIGGRAPH Asia-era paper; source type: academic).
27. [I] Anime layouts commonly use a strong wide-angle look (close subject, large hands/feet, steep floor lines) in action shots; layout staff also criticize poorly matched eye levels that make a standing character look sunk into the floor (trade-press interview, single animator). Lower confidence.
28. [F] Optical accuracy test: one image has one EL and one set of VPs per object family; exaggerated looks still need consistent HL placement, or the result reads as warped or "sunk".

## 3. Failure modes
| Symptom | Cause | Fix |
|---|---|---|
| Character seems to sink into or float over the floor | HL/EL inconsistent between subject and background | State one camera height and one horizon for both |
| Prompt asks "wide-angle lens" and "flat compressed background" | Contradictory lens feel | Pick one: wide + close, or telephoto + distance |
| Ground-level camera and bird's-eye view in the same prompt | Conflicting EL | Choose one height; describe the other as a feature in the scene |
| Everything sharp but "faked bokeh" with sharp edges | DoF described as blur without a focus plane | Name what is sharp and what blurs, and why (distance) |
| Face distorted, huge nose/hands | Extreme wide lens + subject too close | Use 50-85 mm feel for faces; reserve 24 mm exaggeration for hands/weapon-free action reach |
| Distant mountains as vivid as foreground | No atmospheric fade | Specify lighter, bluer, lower-contrast far layers |
| Skyline/room verticals lean unexpectedly | Tilted camera (3-point) unrequested | Say "level camera, verticals straight" or accept the lean on purpose |
| Dutch tilt reads as an error | Tilt on a calm shot | Use a moderate tilt tied to tension; avoid combining with other distortion |
| Foreshortened arm looks short and wrong | Occlusion/size overlap not drawn | Describe near hand large, forearm overlapped by it, shoulder smaller |
| Blurry subject, sharp background | Focus plane on wrong layer | State "subject in sharp focus; background blurred" |

## 4. Prompt translation
| Intent | Phrase |
|---|---|
| Camera at standing eye level | "eye-level camera, horizon at chest height, verticals straight" |
| Low camera, imposing | "low camera near the ground, looking up, sky visible behind subject" |
| Extreme low | "worm's-eye view, strong upward convergence, subject towering overhead" |
| High camera | "high-angle shot looking down, floor fills the frame, head tops visible" |
| Straight down | "bird's-eye view, near-vertical downward camera, ground pattern visible" |
| Over-the-shoulder | "over-the-shoulder shot, near shoulder blurred at frame edge, subject sharp" |
| Tilted frame | "Dutch angle, horizon tilted about 15 degrees, tense mood" |
| Wide exaggeration (anime-like) | "wide-angle look, close fist large in foreground, steep floor lines converging" |
| Neutral/natural lens | "50 mm look, natural proportions, mild perspective" |
| Portrait lens | "85 mm portrait look, flattering face proportions, soft background" |
| Long lens stacking | "telephoto look, distant background stacked close behind subject" |
| Environment scale | "24 mm wide view, small figure, large architecture around" |
| Shallow depth | "shallow depth of field, subject sharp, background in soft round bokeh" |
| Deep focus | "deep focus, foreground to background all sharp, small aperture" |
| Layer separation | "sharp midground subject, blurred foreground leaves, hazy pale background" |
| Atmospheric depth | "distant layers paler, bluer, lower contrast, haze between ridges" |
| Foreshortening | "arm reaching toward camera, hand large, forearm foreshortened and overlapped" |
| Fisheye | "fisheye lens, strongly curved straight lines at edges, 180 degree view" |

## 5. Verification checklist
1. Does the prompt state exactly one camera height/angle (not two incompatible ones)?
2. Is the lens feel (wide/normal/long) consistent with the stated subject distance and background compression?
3. Does any phrase pair "wide-angle" with "compressed/flat" (or "telephoto" with "stretched, huge foreground")?
4. If bokeh/blur is requested, is the focus plane (sharp subject) named?
5. Are far layers given atmospheric fade (paler, cooler, lower contrast) where the scene is outdoors or hazy?
6. For exaggerated perspective, is a single horizon/eye level still implied for subject and background?
7. Does the prompt use concrete visible results (convergence, size difference, blur) instead of only theory names?
8. Is a Dutch tilt or fisheye used at most once and justified by mood?

## Sources
- Key Aspects of Perspective (Coalinga College, LibreTexts) - https://human.libretexts.org/Courses/Coalinga_College/Drawing_Perspectives/04%3A_Linear_Perspective/4.02%3A_Key_Aspects_of_Perspective - A
- Visual Characteristics of Atmospheric Perspective (Coalinga College, LibreTexts) - https://human.libretexts.org/Courses/Coalinga_College/Drawing_Perspectives/05%3A_Atmospheric_Perspective/5.03%3A_Visual_Characteristics_of_Atmospheric_Perspective - A
- Perspective Distortion, Or: Why Lens Compression Doesn't Exist (PetaPixel) - https://petapixel.com/2018/05/23/perspective-distortion-or-why-lens-compression-doesnt-exist - B
- Fake news: Compression of perspective is a LIE (Digital Camera World) - https://www.digitalcameraworld.com/news/fake-news-compression-of-perspective-is-a-lie - B
- Depth of Field: The Definitive Photography Guide (PhotoPills) - https://photopills.com/articles/depth-of-field-guide - B
- "Anime perspective" by Katsura and Anjyo (ACM SIGGRAPH History Archives) - https://history.siggraph.org/?p=141604 - A
- 10 essential tips to improve your CG layout work (CG Channel) - https://www.cgchannel.com/2018/10/10-essential-tips-to-improve-your-cg-layout-work/ - B
- Animator Eiichi Kuboyama criticizes anime layouts (Anime News Network) - https://animenewsnetwork.com/interest/2019-04-12/the-quintessential-quintuplets-animator-eiichi-kuboyama-criticizes-anime-layouts/.145605 - C
- Understanding Fish-eye Lens (Clip Studio Tips) - https://tips.clip-studio.com/en-us/articles/7870 - B
- FOV table: computed by the author from the standard formula 2*atan(d/2f); not taken from a page.
