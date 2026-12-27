<p align="center"><img src="assets/banner.svg" alt="A Flipper Zero taps the back of a phone, which opens portfolio.bosatek.com" width="100%"></p>

# Flipper Zero NFC business cards

Hold a Flipper Zero to a phone and my site opens. No app, and no physical card needed.

| File | Opens |
|---|---|
| [`portfolio_215.nfc`](nfc/portfolio_215.nfc) | https://portfolio.bosatek.com |
| [`bosatek_215.nfc`](nfc/bosatek_215.nfc) | https://bosatek.com |
| [`linkedin_215.nfc`](nfc/linkedin_215.nfc) | https://www.linkedin.com/in/aden-muhamedagic/ |

## Quick start
1. Copy the `.nfc` files to the `nfc` folder on the Flipper's SD card ([Flipper Lab](https://lab.flipper.net) or qFlipper).
2. On the Flipper: **NFC > Saved >** pick a file **> Emulate**.
3. Hold it to the phone: top edge on iPhone, middle of the back on Android. On iPhone, tap the banner that appears after a moment.

Want a real card or sticker instead? The [guide](GUIDE.md) covers writing, testing and locking one.

## Use your own links
Edit `URLS` in [`make_tags.py`](make_tags.py), keeping the three names or updating `.gitignore` to match, then run:

```sh
python make_tags.py
```

It builds NTAG213 and NTAG215 files using only the Python standard library, and decodes each one again to check the link.

## Safety
- Lock and password-protect any card you write, or anyone's phone can rewrite it.
- Never commit dumps of real cards (hotel, student ID, payment). `.gitignore` blocks all other `.nfc` files by default.
- Only write to cards you own.

*Not affiliated with Flipper Devices.*
