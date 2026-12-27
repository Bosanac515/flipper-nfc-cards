# Flipper Zero NFC business cards

## What goes where
| File (in `nfc/`) | Opens |
|---|---|
| `portfolio_*` | https://portfolio.bosatek.com |
| `bosatek_*` | https://bosatek.com |
| `linkedin_*` | https://www.linkedin.com/in/aden-muhamedagic/ |

The repo ships the `215` files. For `213` cards, run `python make_tags.py` to build them.

One card opens one link. If you only make one kind, make **portfolio**: it already links to your LinkedIn and bosatek.com.

## You need
- Flipper Zero with a microSD card and current firmware
- Blank **NTAG213** or **NTAG215** cards (either is plenty for a link)
- A phone for testing

## 1. Check your blank card
Flipper: **NFC > Read**, hold the card flat on the Flipper's back. Note whether it says NTAG213 or NTAG215, and use the files ending in that number.

## 2. Upload the files
Copy the `.nfc` files into the **nfc** folder on the SD card. Use one of these:

- **Flipper Lab (the website):** open https://lab.flipper.net in Chrome or Edge, plug in the Flipper by USB, press **Connect**, open **Files**, go to the SD card's `nfc` folder and upload.
- **qFlipper (desktop app):** open the **File manager** tab, go to `SD Card/nfc` and drag the files in.

Close one before opening the other; only one can use the USB connection.

## 3. Write a card
1. On the Flipper: **NFC > Saved >** pick the file **> Write**.
2. Hold the blank card on the back until it reports success. The prompt "Apply the initial card only" just means: a card of the same type.

## 4. Test it
Tap the card with your phone, screen on and unlocked (iPhone: near the top edge; Android: middle of the back). Open the link and check it is the right page. **Do this before locking.**

## 5. Lock it (don't skip)
A freshly written card can be **rewritten by anyone's phone**, for example to point at a phishing page with your name on the card.

Install **NFC Tools** (by WAKDEV) from the Flipper Apps catalog (also on [GitHub](https://github.com/wakdev/nfctools-fz)). Then, in this order:

1. **Other > Lock Tag.** Makes the link read-only **forever**. There is no undo.
2. **Other > Set Password.** The lock does not cover the card's protection settings. Without your own password, someone could set one and stop phones reading the card. Use a random password used nowhere else (it travels unencrypted over NFC) and save it in your password manager.

Tap with your phone once more afterwards.

Because a locked card can never change, keep those URLs alive. If you ever change your LinkedIn URL, the LinkedIn cards stop working.

## No card on you?
**NFC > Saved >** pick a file **> Emulate**, and hold the Flipper to the other person's phone. It acts as the card.

## If something fails
| Message or symptom | Fix |
|---|---|
| "Card of the same type should be presented" | Use the other number (213 vs 215) |
| "Card protected by password, AUTH0 or lock bits" | The card is already locked or protected; use a fresh one |
| Phone does nothing | Turn NFC on (Android), remove a thick case, move the card slowly; don't use metal cards |
| File doesn't show under Saved | Check it is in the SD card's `nfc` folder and ends in `.nfc` |

## Changing a link later
Edit `URLS` in `make_tags.py`, run `python make_tags.py`, and upload the new files.

## Ultralight C (old hotel cards)
The built-in **Write** does not support this chip, so use **NFC Tools**. Type commands in **Other > NFC Commands** without spaces. Replies are 16 bytes, counted from 1.

**1. Check the card. Skip it if anything differs.**
- `3000`: bytes 11 to 16 must all be `00`
- `3028`: bytes 1 and 2 must be `00`, byte 9 must be `30`

**2. Make it readable by phones** (permanent): `A203E1101200`

**3. Write the link:** **Write > URL**, then test with your phone.

**4. Optional: lock it.** Skip this if you may change the link; then **Write > URL** works again any time. Locking is permanent: `A2020000FFFF`, then `A228FFFF0000`. No password needed; this also locks the card's password settings.

**Every `A2` command shows "ISO 14443-3A error (code 6)", even when it works.** Confirm by reading again:
- after step 2, `3000` bytes 13 to 16 are `E1 10 12 00`
- after step 4, `3000` bytes 11 and 12 are `FF FF`, and `3028` bytes 1 and 2 are `FF FF`

Old hotel data may remain behind the link. Phones ignore it.
