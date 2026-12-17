# Embeds

Read when embedding images, PDFs, audio, bases, lists or search results.

An embed is a wikilink with a leading `!`; the target's content appears in place. The target must exist by file name, like any link.

## Notes and sections

```markdown
![[Note]]
![[Note#Heading]]
![[Note#^block-id]]
```

## Images

```markdown
![[image.png]]
![[image.png|300]]          width only, aspect ratio kept
![[image.png|640x480]]      width x height
![Alt text](https://example.com/pic.png)
![Alt text|300](https://example.com/pic.png)
```

For an external image the size goes after the alt text, separated by `|`.

## Audio and video

```markdown
![[recording.mp3]]
![[clip.ogg]]
```

Other media formats the app supports embed the same way.

## PDF

```markdown
![[paper.pdf]]
![[paper.pdf#page=3]]
![[paper.pdf#height=400]]
```

## Bases

```markdown
![[Projects.base]]
![[Projects.base#View name]]
```

The view name is the `name` of a view inside the file. Format rules for `.base`: `obsidian-bases`.

## A list

Put a block id on its own line after the list, then embed that id:

```markdown
- First
- Second

^shopping

![[Note#^shopping]]
```

## Search results

A fenced block with the language `query` embeds live search results:

````markdown
```query
tag:#project status:done
```
````
