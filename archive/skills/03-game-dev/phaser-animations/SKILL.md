---
name: phaser-animations
description: "Implement and debug frame animations in Phaser 4: register global animations safely in this.anims (guarding duplicates across Scene restarts with this.anims.exists), generate spritesheet/atlas frames cleanly (watching generateFrameNames end=0 default and zeroPad), drive Sprite Animation State (sprite.play(key, true) in update loops, playAfterDelay, chain, timeScale), handle per-Sprite vs AnimationManager events ('add'/'remove', animationcomplete vs animationstop when play interrupts), and load Aseprite/JSON animations. Not for GSAP/SVG web animations (`gsap-core`, `svg-character-animation`). Use when building or debugging Phaser 4 spritesheet, atlas, or Aseprite frame animations."
---

# Phaser 4 Sprite Animations

One idea: **definitions live once in the global `this.anims` (`AnimationManager`), playback state lives per Sprite in `sprite.anims` (`AnimationState`), and scene-restart bugs come from skipping `exists()`, `ignoreIfPlaying`, and event-target distinctions.**

## 1. Global Creation (`this.anims`) vs Scene Restarts

Create animations in `create()` after textures load, and **always guard with `this.anims.exists(key)`** — `this.anims` persists globally across Scenes, so restarting a Scene and recreating an existing key logs a warning and discards edits:

```js
if (!this.anims.exists("walk")) {
  this.anims.create({
    key: "walk",
    frames: this.anims.generateFrameNumbers("hero", { start: 0, end: 7 }),
    frameRate: 10,
    repeat: -1,
  });
}
```

Wait to bind Sprite updates until the Sprite is actually on the Scene update list (`this.add.sprite(...)` or `scene.add.existing(this)` in custom Sprite subclasses).

## 2. Spritesheet, Atlas, and Aseprite Frame Traps

- **`generateFrameNames` default trap:** passing an options object to `generateFrameNames(key, { prefix, start, ... })` sets `end: 0` by default — always set `end` explicitly (omit the config object altogether to use every atlas frame in atlas order). Use `zeroPad` (`zeroPad: 4` -> `ruby_0001`).
- **`frameRate` vs `duration`:** `frameRate` (default `24` fps) always beats `duration` if both are supplied; set an explicit `frameRate` if you later inspect `anim.duration`, and note that passing `frameRate`/`duration` to `sprite.play(...)` drops per-frame custom durations (use `timeScale` to scale speed while keeping per-frame weights).
- **Aseprite & JSON:** `this.load.aseprite(key, png, json)` -> `this.anims.createFromAseprite(key, tags)` creates tagged loops automatically after load completes.

## 3. Playback, Chaining, and Event Pitfalls

- **`update()` loop guard:** call `sprite.play("walk", true)` (`ignoreIfPlaying = true`), otherwise `sprite.play("walk")` restarts frame `0` on every tick!
- **Play-over-playing fires `animationstop`:** calling `sprite.play(other)` over an active animation fires `animationstop`, **not** `animationcomplete`. Chain smoothly with `sprite.chain(["next", "idle"])` or `sprite.playAfterRepeat(...)`.
- **`setFrame` race:** calling `setFrame()` on an animating Sprite is overwritten on the next tick — call `sprite.stop()` first.
- **Events target the Sprite, Manager uses `'add'`/`'remove'`:** completion/update events (`animationcomplete`, `animationcomplete-<key>`, `animationstop`) fire on the **Sprite**, while `this.anims` manager events are `'add'` and `'remove'` (never `'addanimation'`).

## Quick Decision Checklist

- [ ] `this.anims.exists(key)` guarded against Scene restarts?
- [ ] `generateFrameNames` sets explicit `end` and `zeroPad`; `sprite.play(key, true)` used inside `update()`?
- [ ] Listeners distinguish `sprite.on("animationcomplete")` vs `animationstop` and `this.anims.on("add"|"remove")`?

## Deep references

- [references/sources.md](references/sources.md): origin attribution (`phaser` `animations` skill concepts). Read when auditing provenance or reading limits.
- [references/trigger-evals.md](references/trigger-evals.md): should-trigger and near-miss eval queries. Read when tuning this skill's description.
