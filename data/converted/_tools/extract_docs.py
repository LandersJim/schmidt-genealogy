"""Extract images (with Word crops applied) and text from the genealogy Word docs.

Usage: python3 -I extract_docs.py <raw_inputs_dir> <out_dir>
Writes:
  out/images/<doc-slug>/<doc-slug>-NN.<ext>   (canonical, deduplicated)
  out/data/docs.json                          (everything, for later steps)
"""
import hashlib
import io
import json
import os
import re
import sys
import zipfile

from lxml import etree
from PIL import Image

NS = {
    'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
    'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
    'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
    'wp': 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing',
    'pr': 'http://schemas.openxmlformats.org/package/2006/relationships',
}
W = '{%s}' % NS['w']
A = '{%s}' % NS['a']
R = '{%s}' % NS['r']

# Files replaced by a newer version in raw inputs; skipped entirely.
SUPERSEDED = {'Book Pages_.docx': 'Book Pages_updated.docx'}
# Mostly-text docs: text after the image is body text, not labels.
TEXT_DOCS = {'james-walsh-distillery', 'wwi', 'st-marys-hospital'}

DOC_SLUGS = {
    'Book Pages_updated.docx': 'book-pages',
    'Uilein.docx': 'uihlein',
    "St Mary_s Hospital.docx": 'st-marys-hospital',
    'St X Church & College.docx': 'st-x-church-and-college',
    'William P O_S & Marie U.docx': 'william-p-oshaughnessy-and-marie-uihlein',
    'Schmidt Uncles + Aunt.docx': 'schmidt-uncles-and-aunt',
}


def slugify(name):
    if name in DOC_SLUGS:
        return DOC_SLUGS[name]
    s = name.rsplit('.', 1)[0]
    s = s.replace("O_S", "OS").replace('&', 'and').replace('+', 'and')
    s = re.sub(r'[^A-Za-z0-9]+', '-', s).strip('-').lower()
    return s


def rels(z):
    root = etree.fromstring(z.read('word/_rels/document.xml.rels'))
    out = {}
    for r in root:
        out[r.get('Id')] = (r.get('Target'), r.get('TargetMode'))
    return out


def para_items(p, relmap):
    """Yield ('t', text) / ('img', info) in document order for one paragraph."""
    items = []
    for el in p.iter():
        tag = el.tag
        if tag == W + 't':
            items.append(('t', el.text or ''))
        elif tag == W + 'tab':
            items.append(('t', '\t'))
        elif tag in (W + 'br', W + 'cr'):
            items.append(('t', '\n'))
        elif tag == W + 'hyperlink':
            rid = el.get(R + 'id')
            if rid and rid in relmap:
                items.append(('link_start', relmap[rid][0]))
        elif tag == A + 'blip':
            rid = el.get(R + 'embed')
            blipfill = el.getparent()
            src = blipfill.find('a:srcRect', NS)
            crop = {}
            if src is not None:
                for k in ('l', 't', 'r', 'b'):
                    v = src.get(k)
                    if v:
                        crop[k] = int(v)
            # displayed name/description
            descr = ''
            node = el
            while node is not None and node.tag not in ('{%s}inline' % NS['wp'], '{%s}anchor' % NS['wp']):
                node = node.getparent()
            if node is not None:
                dp = node.find('wp:docPr', NS)
                if dp is not None:
                    descr = (dp.get('descr') or '').strip()
            items.append(('img', {'rid': rid, 'crop': crop, 'descr': descr}))
    return items


def apply_crop(data, ext, crop):
    """Return (bytes, ext, size, cropped_flag). Crop values are 1/1000 of a percent."""
    im = Image.open(io.BytesIO(data))
    w, h = im.size
    pos = {k: max(0, v) for k, v in crop.items()}
    if not any(pos.values()):
        return data, ext, (w, h), False
    l = round(w * pos.get('l', 0) / 100000)
    t = round(h * pos.get('t', 0) / 100000)
    r = w - round(w * pos.get('r', 0) / 100000)
    b = h - round(h * pos.get('b', 0) / 100000)
    if r - l < 2 or b - t < 2:
        return data, ext, (w, h), False
    im2 = im.crop((l, t, r, b))
    buf = io.BytesIO()
    if ext in ('jpg', 'jpeg'):
        if im2.mode not in ('RGB', 'L'):
            im2 = im2.convert('RGB')
        im2.save(buf, 'JPEG', quality=95)
    else:
        im2.save(buf, 'PNG', optimize=True)
    return buf.getvalue(), ext, im2.size, True


def main(raw, out):
    os.makedirs(os.path.join(out, 'images'), exist_ok=True)
    os.makedirs(os.path.join(out, 'data'), exist_ok=True)
    files = sorted(f for f in os.listdir(raw) if f.lower().endswith('.docx') and f not in SUPERSEDED)
    canon = {}  # key -> relative path
    docs = []
    for fname in files:
        slug = slugify(fname)
        z = zipfile.ZipFile(os.path.join(raw, fname))
        relmap = rels(z)
        root = etree.fromstring(z.read('word/document.xml'))
        body = root.find('w:body', NS)
        blocks = []  # sequence of {'type':'text','text':..} / {'type':'img', ...}
        for p in body.iter(W + 'p'):
            items = para_items(p, relmap)
            buf = ''
            links = []
            for kind, val in items:
                if kind == 't':
                    buf += val
                elif kind == 'link_start':
                    links.append(val)
                elif kind == 'img':
                    if buf.strip():
                        blocks.append({'type': 'text', 'text': buf.strip(), 'links': links})
                    buf, links = '', []
                    blocks.append({'type': 'img', **val})
            if buf.strip() or links:
                blocks.append({'type': 'text', 'text': buf.strip(), 'links': links})
        # extract images
        n = 0
        images = []
        for blk in blocks:
            if blk['type'] != 'img':
                continue
            n += 1
            target = relmap[blk['rid']][0]
            media = 'word/' + target if not target.startswith('/') else target[1:]
            data = z.read(media)
            ext = media.rsplit('.', 1)[-1].lower()
            if ext == 'jpeg':
                ext = 'jpg'
            raw_sha = hashlib.sha256(data).hexdigest()
            out_bytes, ext2, size, cropped = apply_crop(data, ext, blk['crop'])
            key = hashlib.sha256(out_bytes).hexdigest()
            name = f'{slug}-{n:02d}.{ext2}'
            if key in canon:
                rel = canon[key]
                dup = True
            else:
                rel = f'images/{slug}/{name}'
                os.makedirs(os.path.join(out, 'images', slug), exist_ok=True)
                with open(os.path.join(out, rel), 'wb') as fh:
                    fh.write(out_bytes)
                canon[key] = rel
                dup = False
            blk.update({'n': n, 'file': rel, 'duplicate': dup, 'cropped': cropped,
                        'crop_raw': blk['crop'], 'width': size[0], 'height': size[1],
                        'media': media, 'raw_sha256': raw_sha, 'sha256': key})
            images.append(blk)
        # captions: text paragraph(s) after a run of images
        i = 0
        while i < len(blocks):
            if blocks[i]['type'] == 'img':
                j = i
                while j < len(blocks) and blocks[j]['type'] == 'img':
                    j += 1
                run = blocks[i:j]
                cap = None
                if j < len(blocks) and blocks[j]['type'] == 'text':
                    t = blocks[j]['text']
                    # a caption is a short source line, not a narrative paragraph
                    if len(t) <= 250:
                        cap = blocks[j]
                        cap['is_caption'] = True
                # labels: further short lines after the caption, before the next image
                labels = []
                if cap is not None and slug not in TEXT_DOCS:
                    k = j + 1
                    while k < len(blocks) and blocks[k]['type'] == 'text' and len(blocks[k]['text']) <= 200:
                        blocks[k]['is_label'] = True
                        labels.append(blocks[k]['text'])
                        k += 1
                for b in run:
                    b['labels'] = labels
                    b['caption'] = cap['text'] if cap else ''
                    b['caption_links'] = cap['links'] if cap else []
                    b['caption_basis'] = ('none' if cap is None else
                                          'below' if len(run) == 1 else
                                          f'shared by {len(run)} images in a row')
                i = j
            else:
                i += 1
        docs.append({'file': fname, 'slug': slug, 'blocks': blocks})
        print(fname, slug, len(images), 'images', sum(1 for b in images if b['duplicate']), 'dups',
              sum(1 for b in images if b['cropped']), 'cropped', file=sys.stderr)
    with open(os.path.join(out, 'data', 'docs.json'), 'w') as fh:
        json.dump(docs, fh, indent=1)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
