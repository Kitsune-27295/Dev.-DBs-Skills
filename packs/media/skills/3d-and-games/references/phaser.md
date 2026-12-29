# Phaser frame animations

Written for Phaser 4; much is shared with Phaser 3. The snippet ran on Phaser 4.3.0; check the installed version and current docs.

## Contents
- Definitions and playback
- Frame generation
- Events
- Debug order

## Definitions and playback
- `this.anims` (AnimationManager) holds definitions, global to the game. `sprite.anims` (AnimationState) holds one sprite's playback.
- Create after textures load, guarded, because a scene restart runs `create()` again and a duplicate key is rejected with a warning (so edits are ignored):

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

- In `update()` use `sprite.play("walk", true)`: the second argument ignores the call if it is already playing, instead of restarting at frame 0 every tick.
- A custom sprite class must be added to the scene (`scene.add.existing(this)`) to animate.
- `setFrame` on an animating sprite is overwritten on the next tick: `stop()` first.
- Sequence with `chain` or `playAfterRepeat` rather than timers.

## Frame generation
- `generateFrameNames(key, config)` defaults `end` to 0, so give `end` explicitly; omit the whole config to take every atlas frame in atlas order. `zeroPad: 4` matches `name_0001`, and `prefix`/`suffix` must match the atlas exactly.
- `frameRate` wins over `duration` when both are set; the default rate is 24.
- Passing `frameRate` or `duration` to `play` overrides per-frame timing; scale speed with `timeScale` to keep it.
- Aseprite: `this.load.aseprite(key, png, json)`, then `this.anims.createFromAseprite(key)` creates one animation per tag.

## Events
- `animationstart`, `animationupdate`, `animationrepeat`, `animationstop`, `animationcomplete` and `animationcomplete-<key>` fire on the sprite.
- Interrupting an animation with another emits `animationstop`, not `animationcomplete`: logic waiting for completion hangs.
- A `repeat: -1` animation never completes.
- The manager emits `add` and `remove`.
- Remove listeners on shutdown, or a restart stacks them.

## Debug order
1. Is the texture loaded and do the frame names match (`this.textures.get(key).getFrameNames()`)?
2. Does the animation exist with the expected frame count (`this.anims.get(key).frames.length`)?
3. Is `play` called once or with ignore-if-playing?
4. Which object is the listener on, and which event fires when interrupted?
