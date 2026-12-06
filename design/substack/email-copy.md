# Tiny Cloth — Substack email header and footer

Paste these into **Settings → Emails → Email headers** on
[tinycloth.substack.com](https://tinycloth.substack.com/). Upload the matching
files from this folder. Substack already adds the mailing address and
unsubscribe line; leave those out of the footer.

## Banner image

1. Open **Settings → Emails**.
2. Next to **Banner image**, choose **Upload**.
3. Prefer `email-banner@2x.png` (2200×440) for sharper type on retina screens.
   If the upload rejects the double-size file, use `email-banner.png` (1100×220).
4. Send yourself a test email from the same page and open it in light and dark
   mode. The paper background is baked into the PNG, so the olive wordmark
   stays readable on a dark inbox.

## Header for all posts

Click **Edit** next to **Header for all posts** and paste:

```text
Drafting, grading, and sewing kids' clothes, written as I learn.
```

Leave paid-subscriber header slots empty. There is no paid tier yet, and a
paid reader should not get a subscribe pitch on every post.

## Footer

Open **Preview more options…** (or the footer editor on the same Email
headers page) and paste:

```text
The working notes — measurements, blocks, and one garment at a time — are on the site:
https://learn-and-build-sewing.vercel.app
```

## Publication wordmark (website header)

The email banner does not appear on the Substack website. To match the site
header there:

1. Open the **Website editor → Assets → Wordmark**.
2. Upload `wordmark.png` (1344×256).

## Files in this folder

| File | Use |
| --- | --- |
| `email-banner.png` | Email banner, 1100×220 |
| `email-banner@2x.png` | Email banner, 2200×440 (preferred) |
| `wordmark.png` | Publication website wordmark, 1344×256 |
| `preview.html` | Local preview of banner, header, and footer |
| `email-banner.html` / `wordmark.html` | Design sources |
| `render.py` | Re-export the PNGs (`python3 design/substack/render.py`) |

## Colors (from the site)

| Token | Hex |
| --- | --- |
| Paper background | `#f7f4ee` |
| Olive accent | `#556246` |
| Muted text | `#585c54` |
| Hairline border | `#ddd8cc` |
