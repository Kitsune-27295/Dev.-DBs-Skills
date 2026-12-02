# Imagery and material

Read when deciding what a page shows: pictures, product screens, stand-ins, icons, logos, video, texture. A page looks made when it shows the real thing (the place, the food, the object, the hands at work, the product running) and generated when it shows a gradient box, a drawing of a loaf, or a heading with nothing under it. Numbers are taste defaults unless marked.

## 1. What fills a page, in order

Use the first that fits:

1. **The owner's own images and recordings.** They win every slot.
2. **Screenshots of the real product**, taken whenever it can be reached (a URL, a running dev server, a project that starts with one command, a desktop or phone app on this machine). A real screen beats any picture of one.
3. **The product built**, only when nothing can be captured yet (section 3).
4. **Licensed photographs** (section 4).
5. **Generated stills**, only when the owner asked for them or the subject cannot be photographed (section 5).
6. **Type at full scale**, when the page is about words.

Which briefs want which:

- **A place, material, food, object, craft, event, people at work** (bakery, ski school, gin, weaving studio, tailor): photographs lead. The hero photograph is the largest thing on the first screen (full-bleed behind the head, or beside it at 60-75% of screen height). Two to four more carry the page, one large, each on its subject (an off-subject picture is cut, never kept to fill a count), with sections of material alone between them (menu as rows, hours as a table, a statement), so pictures take a quarter to a third of the page.
- **Software:** the product leads and the hero visual is its interface. One or two photographs may set the scene if each passes the deletion test: remove it and the page loses a fact. A city at night, a laptop on a desk, an office building fail it.
- **Words** (docs, API, CLI, specimen, manifesto): type and code carry it; one full-bleed photograph at most. A manifesto about something physical (repair, a river) shows it like any other page.

A photograph never stands in for a fact: numbers, names and claims stay in type, and a picture of a person never stands in for a customer, teammate or testimonial.

## 2. Show, do not describe

- **Prove, do not claim.** Show the subject doing its job: the interface at work, the mechanism dramatised, specifics a competitor could not paste in. Demonstration data is design material: author it at full fidelity and label it synthetic where a visitor could mistake it; claims stay uninventable.
- **Author the assets; never substitute chrome.** Strong surfaces live on carefully made content (names, entries, covers, thumbnails, textures). Gradients, glass, generic icon tiles and many-vertex `clip-path` polygons where an authored asset belongs are the gap wearing chrome. Content is authorable, claims are labelable, no section is omittable.
- **Search for the subject's physical object, not the category:** one decisive photograph beats five mediocre ones. Verify that every image URL resolves.
- **Geometric masks are not organic edges.** A circle, polygon or radial-gradient cutout approximating a subject's contour reads worse than omitting the effect; derive an alpha matte from the real image, or produce a cut-out asset.
- **Print material is drawn in its own technique.** A world whose illustration is engraved, etched or pen-and-ink is drawn as line: strokes carry form, hatching (patterns clipped to each shape) carries tone, colour sits inside the lines as a translucent wash. Flat fills under a thin outline read as clip-art. Use the world's own assets or one drawn subject per plate; never write a drawing engine.
- **Build the technique itself** when a world names one (canvas, WebGL, view transitions, generative motion), not a static imitation.
- **Medium by what the pixels are.** Code draws what the page draws (rules, type, geometry, diagrams, anything that reflows or reacts). A raster carries what the world paints (material, grain, cloth, paper fibre, photography, sculpted or painted surfaces). Anything else the visual invented and the copy does not support is cut early. A raster region needs a real source (the owner's asset, a licensed photograph, a generated still); a region painted as a picture never becomes a drawing, and a region must not change medium silently mid-build.

## 3. The product: capture first, build only when you cannot

- **Capture.** Find the product (URL, running server, project folder, app on the machine; start it if needed on a free port and stop it afterwards), put it in the state that tells the page's story, and take 2x captures at desktop (about 1440 x 900) and phone (about 390 x 844), or one element. Look at every capture before it ships: nothing personal on screen (names, emails, tokens, paths), no error states unless they are the point, no debug overlays. Use several: the main screen in the hero, a detail cropped large lower down, a second screen, the phone view. A terminal tool is captured by running it and setting its real output in a code block.
- **Frame it in the page's system:** the page's radius and an inset outline, never a drawn browser bar, device frame, traffic lights or notch. Crop to the part that sells, keep text legible at displayed size, never upscale, never retouch what the product shows.
- **Build it only when it cannot be captured** (an idea, an unbuilt product, nothing reachable): the product's main screen in markup and CSS with real controls, at least eight elements, the brief's nouns, the page's surfaces and type, at hero-visual size. Sample values read as samples (`example.com`, round plausible amounts), never a figure a visitor could take as a claim. It sits in a replaceable slot and the hand-off names which screens to capture once the product runs. Never build a mock of a product you could have captured.
- A working control (a calculator on the owner's prices, a booking form) is a fine section and a fine close, once a page; it is not the default hero.

## 4. Slots, stand-ins and credits

- **A slot** is any picture the owner will replace: a name (`hero`, `demo-2`), a note of what belongs there, and a real size (`aspect-ratio` or fixed height). It swaps without touching layout. A slot always shows something (the owner's image, a licensed photograph, or the product built at full fidelity); its wash is only the colour behind a photo while it loads, and a slot showing only its wash is an empty picture.
- No visible placeholder labels ("your screenshot here", ratio notes, "sample" chips); the hand-off carries that. Text over a slotted photograph sits in a sibling layer above it. Never more than four empty-looking slots in a row, never a set of frames for things the page has no pictures of (a team, a list of venues): set those in type.
- **Licensed photographs:** use only images the owner supplied or that come from a source whose licence you can read (public domain, CC0, CC BY, CC BY-SA from a commons-style library). **Never write an image URL from memory** and never take one from a stock site whose terms bar automated selection. **Credit every attributed photo** on the page (one line in the footer, "Photographs:" then each credit, in the footer's small style; the credit never goes under the picture as a caption). Keep `srcset` and `sizes`, crop with the frame (`aspect-ratio`, `object-fit: cover`, an `object-position` that holds the subject).
- **The hero photograph is the LCP:** high fetch priority, never lazy; every other image is lazy. A full-bleed or hero frame wants a source of 2400 px or more on its long side; smaller goes soft at 1920. For production, download picks into the project; drafts may hot-link thumbnails.
- **Hand-off:** list every stand-in and built sample with its slot, size and what the owner's own picture should show.

## 5. Placing and treating photographs

- **Big or not at all.** Six of twelve columns and 440 px tall or more, or full-bleed; at thumbnail size it reads as clip art (a set of four or more may run smaller, each with its fact). Delete the picture in your head: if the screen says the same thing, it is too weak or too small.
- **One subject a frame, cropped tight,** weight leaning toward the text. Vary ratio (4:5 beside text, 16:9 or 21:9 across, 1:1 in a pair) and size (8 and 4 columns; three equal frames only for a true set).
- **Balance.** Below the hero, photographs take at most a third of the page (up to 45% on photographic or portfolio shapes); past that it is a stock gallery. Never two photograph-led sections in a row; follow a picture with a section the page's type, rules, colour or product carry alone. Software pages alternate product with type-led sections and take one or two photographs. When in doubt, cut the weakest picture and set its fact large.
- **Text over a photograph** sits on its calmest part over a scrim from the page's ink (a gradient from the text's edge, about 35-65%) behind the text's side only, at 4.5:1 or better against the image; never centred white type on a busy frame. A system that refuses gradients uses a solid ink plate.
- **Captions are facts** (the dish and its price, the room and its hours, the date and place), beside or under the picture; never a caption that claims a stand-in as the owner's person, place or product.
- **One treatment on every photograph**, the owner's own included: natural, warm, muted, mono, a two-token duotone, or a one-token tint, with small adjustments. A duotone or tint flattens a pale subject (snow, a white wall) into an empty field: choose frames with tonal range and look at each through the treatment.
- **The frame is the system's:** its radius, an inset outline of ink at 6-10% (`outline: 1px solid ...; outline-offset: -1px`), its texture if any. Never a border and a wide shadow together.

## 6. Generated stills, and what never ships

Generated stills only on request or for subjects a library cannot reach. Prompt like a photographer: one concrete subject, the place, the light and the lens, "no text, no people facing the camera". Look at every result; six fingers, doubled furniture and melted labels go back. Same treatment and frame as any photo; record the source in the hand-off. Never auto-generate.

**Never:** a drawn illustration (an SVG or CSS figure of an object, plant, animal, person, product, building or scene past icon size; SVG is for icons from one set, the owner's logo, charts and diagrams of real data, and plain geometry); an empty picture (a slot or gradient field showing only its wash); a counting device (24 or more identical marks for a quantity: set the number); illustration packs and mascots (isometric scenes, 3D blobs); stock faces as proof; a logo wall without the owner's logos; mesh blobs, orbs or aurora behind text; an image that zooms or rotates on hover; text baked into a picture; a photo of a screen showing someone else's interface.

## 7. Icons, logos, video, 3D

- **Icons:** one library a page, one stroke width and style, at 16, 20, 24 or 32 px on the set's grid (a 24 viewBox at 24 px, never scaled to 19), `currentColor`, aligned to the first line of multi-line text, never in a coloured tile, never an emoji. A button with an icon pads the icon side by its vertical padding. Decorative inline SVG and canvas are hidden from assistive tech; meaningful ones are labelled.
- **Logos:** the owner's own, monochrome, one treatment a row, 32-48 px tall (20-28 in a footer); a brand-icon set only for a platform the page names; never an invented wall; never redraw a real mark.
- **Video:** the owner's footage; `autoplay muted loop playsinline` with a poster, modern codecs then a fallback, about 2 MB per ten seconds, a visible pause control on any loop past five seconds, captions when it speaks.
- **3D and WebGL** only when the product is 3D and the visitor handles it, with a still fallback. CSS and registered custom properties first; a motion library for orchestrated entrances in a component framework; a timeline engine only when a timeline is the product.

## 8. Texture and print artifacts: a budgeted vocabulary

Texture is a treatment with a budget, never ambience: grain smeared everywhere is a generated-page tic; grain from this list on a system that earns it is craft.

- **One artifact family per page** (grain, halftone, misregistration, scanline or deckle, never two). A risograph look is one family. A halftone that treats one photograph belongs to the image and does not count.
- **Tokened opacity:** page-wide at 0.08 or less; scoped to a card or plate 0.15 or less; under running body text 0.05 or nothing. A very low-frequency fibre wash may reach 0.12 page-wide with contrast measured on the result.
- **Never animated; `pointer-events: none`; hidden from assistive tech;** pure CSS or a data-URI filter (no image request); contrast measured on the textured result, not the flat token.
- **Grain:** a speck noise (a fractal-noise filter whose alpha is pushed up so specks read at 1x), dark specks on light grounds and light on dark. **Halftone:** a radial-gradient dot screen sized by a token (about 12 px pitch, 1.5 px dot), on plate fills and bands, never under type, dot in ink or one spot colour. **Misregistration:** two offset copies of one focal word in the system's spot inks behind the word, 1-3 px, once a page, settling once at most, static under reduced motion. **Scanline:** a low-alpha repeating line field on a retro-arcade page, atmosphere only, never a drawn monitor bezel. **Deckle:** a perforated or torn edge on one element class (a ticket, a stamp), never on cards generally.
- **Who earns texture:** a system whose material names it (print lineage: risograph, letterpress, ticket stock, line printer). Never a texture the system does not name, grain on a modern-minimal page, or texture because the page felt flat.

See also [layout-anatomy-and-macrostructures.md](layout-anatomy-and-macrostructures.md) for how pictures balance against other sections and [floor-and-gates.md](floor-and-gates.md) items 20, 21 and 24.
