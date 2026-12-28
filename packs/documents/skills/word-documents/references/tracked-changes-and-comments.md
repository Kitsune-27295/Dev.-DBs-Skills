# Tracked changes and comments

## Revision markup

- Insertion: `w:ins` around runs. Deletion: `w:del` around runs whose text element is `w:delText`, not `w:t`
  (field code text becomes `w:delInstrText`).
- Each revision carries `w:id` (unique in the document), `w:author`, `w:date`.
- Keep the run's `w:rPr` in both the deleted and the inserted run, or formatting is lost.
- Deleting a whole paragraph also marks its paragraph mark: an empty `w:del` as the first child of
  `w:pPr/w:rPr`. Element order is fixed by the schema.
- Another author's revision is never rewritten. To undo their insertion, put your `w:del` inside their `w:ins`;
  to restore their deletion, add your own `w:ins` after their `w:del`.
- The author name is the one the user wants to appear; ask rather than inventing a person's name.

## Tracked replacement inside one run (ran with python-docx 1.2.0)

```python
import copy, datetime
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def el(tag, **attrs):
    e = OxmlElement(tag)
    for k, v in attrs.items():
        e.set(qn("w:" + k), v)
    return e

def run_like(run, text, tag="w:t"):
    r = el("w:r")
    if run._r.rPr is not None:
        r.append(copy.deepcopy(run._r.rPr))
    t = el(tag); t.text = text
    t.set(qn("xml:space"), "preserve")
    r.append(t)
    return r

def tracked_replace(run, old, new, author, change_id):
    before, hit, after = run.text.partition(old)
    if not hit:
        return False
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    meta = dict(author=author, date=stamp)
    dele = el("w:del", id=str(change_id), **meta); dele.append(run_like(run, old, "w:delText"))
    ins = el("w:ins", id=str(change_id + 1), **meta); ins.append(run_like(run, new))
    anchor = run._r
    for node in [run_like(run, before), dele, ins, run_like(run, after)]:
        anchor.addprevious(node)
    anchor.getparent().remove(anchor)
    return True
```

It assumes the run holds only text and that `old` sits in one run; split across runs, merge or split first.
After it, `paragraph.text` shows neither version, so verify with the XML walk in
[reading-and-editing-xml.md](reading-and-editing-xml.md).

## Comments

python-docx 1.2.0 has `document.add_comment(runs, text=..., author=..., initials=...)`, which anchors the comment
to a run or a run sequence; check current docs. Its API shows no reply threading or "resolved" state: those live in
additional parts (`commentsExtended.xml` and related), written by hand. A comment in `comments.xml` without its
range start, range end and reference in the document body is not visible on the page.

## Accepting all revisions

Do it only on request, on a copy. Automated accepters can leave an empty list item where a whole paragraph was
deleted; check the XML before calling that a defect or a success.
